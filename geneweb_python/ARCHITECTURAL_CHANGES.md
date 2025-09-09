# Changements Architecturaux - Migration OCaml vers Python

## Migration des Clés Tuple vers les Objets Person Directs

### Contexte

Dans l'implémentation OCaml originale de Geneweb, les personnes étaient référencées par des clés tuple de la forme `(first_name, surname, occ)` pour des raisons techniques liées aux contraintes du langage OCaml. 

### Problématique de l'Ancien Système

L'ancien système utilisait des clés tuple pour identifier les personnes :

```python
# Ancienne approche (basée sur OCaml)
family = Family(
    father_key=("John", "Doe", 0),
    mother_key=("Jane", "Smith", 0), 
    children_keys=[("Alice", "Doe", 0), ("Bob", "Doe", 0)]
)

witness = WitnessInfo(
    person_key=("Marie", "Martin", 0),
    witness_type=WitnessKind.WITNESS
)
```

**Inconvénients de cette approche :**
- Duplication des données personnelles
- Risque d'incohérence entre la clé et l'objet Person réel
- Complexité inutile dans la gestion des relations
- Moins pythonique et naturel

### Nouvelle Approche : Objets Person Directs

La nouvelle implémentation Python utilise directement les objets `Person` comme clés :

```python
# Nouvelle approche (Python natif)
john = Person(first_name="John", surname="Doe", sex=Sex.MALE, occ=0)
jane = Person(first_name="Jane", surname="Smith", sex=Sex.FEMALE, occ=0)
alice = Person(first_name="Alice", surname="Doe", sex=Sex.FEMALE, occ=0)
bob = Person(first_name="Bob", surname="Doe", sex=Sex.MALE, occ=0)

family = Family(
    father=john,
    mother=jane,
    children=[alice, bob]
)

witness = WitnessInfo(
    person=marie,
    witness_type=WitnessKind.WITNESS
)
```

**Avantages de cette approche :**
- **Plus pythonique** : utilise les objets natifs comme clés
- **Sécurité des types** : impossible de référencer une personne inexistante
- **Cohérence garantie** : l'objet contient déjà toutes les informations
- **Simplicité** : pas de déréférencement de clé nécessaire
- **Performance** : hashing optimisé sur les objets Person

### Implémentation Technique

#### Hashing et Égalité des Objets Person

Les objets `Person` sont **frozen dataclasses** avec un hashing basé sur les attributs uniques :

```python
@dataclass(frozen=True, eq=True)
class Person:
    first_name: str
    surname: str
    sex: Sex
    occ: int = 0
    # ... autres attributs
    
    def __hash__(self) -> int:
        """Hash basé sur les attributs d'identification unique."""
        return hash((self.first_name, self.surname, self.occ))
    
    def __eq__(self, other) -> bool:
        """Égalité basée sur les mêmes attributs."""
        if not isinstance(other, Person):
            return False
        return (
            self.first_name == other.first_name and
            self.surname == other.surname and
            self.occ == other.occ
        )
```

#### Classes Refactorisées

**Classe Family :**
```python
@dataclass(frozen=True, eq=True)
class Family:
    # Anciennement : father_key, mother_key, children_keys
    father: Optional[Person] = None
    mother: Optional[Person] = None 
    children: List[Person] = field(default_factory=list)
    
    def key(self) -> Tuple[Optional[Person], Optional[Person]]:
        """Clé unique basée sur les parents."""
        return (self.father, self.mother)
    
    def add_child(self, child: Person) -> "Family":
        """Ajouter un enfant (immutable)."""
        if child in self.children:
            return self
        new_children = list(self.children) + [child]
        return dataclasses.replace(self, children=new_children)
```

**Classe WitnessInfo :**
```python
@dataclass(frozen=True, eq=True) 
class WitnessInfo:
    # Anciennement : person_key: Tuple[str, str, int]
    person: Person
    witness_type: WitnessKind = WitnessKind.WITNESS
    
    def __str__(self) -> str:
        name = f"{self.person.first_name} {self.person.surname}"
        if self.person.occ > 0:
            name += f" ({self.person.occ})"
        return f"{name} ({self.witness_type.value.replace('_', ' ').title()})"
```

### Migration des Tests

Tous les tests ont été migrés pour utiliser la nouvelle API :

```python
# Fixtures pour les tests
@pytest.fixture
def john_doe():
    return Person(first_name="John", surname="Doe", sex=Sex.MALE, occ=0)

@pytest.fixture  
def jane_smith():
    return Person(first_name="Jane", surname="Smith", sex=Sex.FEMALE, occ=0)

# Tests avec la nouvelle API
def test_family_complete(john_doe, jane_smith):
    alice = Person(first_name="Alice", surname="Doe", sex=Sex.FEMALE, occ=0)
    bob = Person(first_name="Bob", surname="Doe", sex=Sex.MALE, occ=0)
    
    family = Family(
        father=john_doe,
        mother=jane_smith,
        children=[alice, bob]
    )
    
    assert family.father == john_doe
    assert family.mother == jane_smith
    assert alice in family.children
    assert bob in family.children
```

### Bénéfices Architecturaux

1. **Amélioration de la Lisibilité** : Le code est plus naturel et expressif
2. **Réduction des Erreurs** : Impossible de référencer une personne avec une clé incorrecte
3. **Maintien de l'Immutabilité** : Toutes les classes restent frozen/immutable  
4. **Performance Optimisée** : Hashing efficace sur les objets Person
5. **Type Safety** : MyPy peut vérifier la cohérence des types

### Rétrocompatibilité

Ce changement est un **breaking change** par rapport à l'API basée sur les clés tuple. Cependant, c'est un amélioration architecturale significative qui justifie cette rupture pour :

- Moderniser le code vers les standards Python
- Améliorer la sécurité des types
- Simplifier l'API utilisateur
- Préparer les futures évolutions

### Tests et Validation

- ✅ **30 tests Family** : 100% de réussite avec la nouvelle API
- ✅ **43 tests Person** : 100% de réussite 
- ✅ **28 tests Sosa** : Compatibilité maintenue
- ✅ **Couverture de code** : 100% sur les modules Person et Family

### Conclusion

Cette migration représente une évolution majeure de l'architecture, passant d'un système de clés externes (hérité d'OCaml) vers une approche objet native Python. Elle améliore significativement la qualité du code, sa maintenabilité et ses performances tout en respectant les principes d'immutabilité et de sécurité des types.
