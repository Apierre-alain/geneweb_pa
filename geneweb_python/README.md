# Geneweb Python Implementation

A Test-Driven Development (TDD) migration of the Geneweb genealogy software from OCaml to Python.

## Project Structure

```
geneweb_python/
├── src/                    # Source code
│   ├── geneweb/           # Main package
│   │   ├── core/          # Core domain models
│   │   ├── utils/         # Utility functions
│   │   ├── calendar/      # Calendar systems
│   │   ├── wiki/          # Wiki markup parser
│   │   └── place/         # Place management
├── tests/                 # Test suite
│   ├── unit/             # Unit tests
│   ├── integration/      # Integration tests
│   └── fixtures/         # Test data
├── docs/                 # Documentation
└── htmlcov/              # Coverage reports
```

## TDD Development Process

This project follows strict Test-Driven Development:

1. **🔴 RED**: Write a failing test
2. **🟢 GREEN**: Write minimal code to pass
3. **🔵 REFACTOR**: Improve code quality

## Quick Start

### Setup Development Environment

```bash
# Install development dependencies
pip install -e ".[dev]"

# Setup pre-commit hooks
pre-commit install

# Run initial test suite
pytest
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test categories
pytest -m unit          # Unit tests only
pytest -m integration   # Integration tests only
pytest -m tdd           # TDD cycle tests

# Run tests in parallel
pytest -n auto
```

### Code Quality

```bash
# Format code
black src tests

# Sort imports
isort src tests

# Type checking
mypy src

# Linting
flake8 src tests
```

## Test Coverage Goals

- **Target**: 50 tests (matching OCaml implementation)
- **Minimum Coverage**: 90%
- **Categories**:
  - Sosa: 6 tests
  - Place: 5 tests
  - Calendar: 7 tests
  - Wiki: 16 tests
  - Utils: 15 tests
  - Integration: 1 test

## Development Status

- [x] Project setup
- [x] Core domain models (Person, Family, Sosa)
- [x] Sosa module (TDD) - 28 tests, 100% coverage
- [x] Person module (TDD) - 43 tests, 100% coverage  
- [x] Family module (TDD) - 30 tests, 100% coverage
- [ ] Place module (TDD)
- [ ] String utilities (TDD)
- [ ] Calendar system (TDD)
- [ ] Wiki parser (TDD)
- [ ] Unicode & HTML utils (TDD)
- [ ] Integration testing
- [ ] Performance validation

## Architectural Improvements

This Python implementation introduces several key improvements over the original OCaml codebase:

### Major Architectural Changes from OCaml

#### 1. Person Object Keys (Breaking Change)
**Previous (OCaml-style)**: Used tuple keys `(first_name, surname, occ)` to reference persons
```python
# Old approach
family = Family(
    father_key=("John", "Doe", 0),
    mother_key=("Jane", "Smith", 0),
    children_keys=[("Alice", "Doe", 0)]
)
```

**Current (Python-native)**: Use `Person` objects directly as keys
```python
# New approach - Person objects as keys
john = Person(first_name="John", surname="Doe", sex=Sex.MALE)
jane = Person(first_name="Jane", surname="Smith", sex=Sex.FEMALE)
alice = Person(first_name="Alice", surname="Doe", sex=Sex.FEMALE)

family = Family(
    father=[john],     # Parents as lists for flexibility
    mother=[jane], 
    children=[alice]
)
```

#### 2. Flexible Parent Modeling
**Innovation**: Parents are now modeled as `Optional[List[Person]]` instead of `Optional[Person]` to support:
- Multiple father figures (biological, adoptive, step-parents)
- Multiple mother figures
- Complex family structures
- Future genealogical requirements

#### 3. Mutable Operations
**Change**: Family modification methods now operate in-place:
```python
# Mutable operations (no return value)
family.add_child(new_child)      # Modifies family directly
family.remove_child(old_child)   # Modifies family directly
```

**Benefits:**
- ✅ More pythonic and type-safe
- ✅ Eliminates key-object inconsistencies  
- ✅ Supports complex family structures
- ✅ Better performance with native object hashing
- ✅ Better IDE support and autocompletion
- ✅ Flexible parent modeling for real genealogy needs

See [ARCHITECTURAL_CHANGES.md](./ARCHITECTURAL_CHANGES.md) for detailed documentation.

## Contributing

1. All new features must be developed using TDD
2. Maintain 90%+ test coverage
3. Follow the existing test patterns
4. Run pre-commit hooks before committing
