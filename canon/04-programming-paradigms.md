# Programming Paradigms and Predictability

Use the paradigm that best models the problem.

## Functional techniques

Prefer for:

- Calculations
- Validation
- Parsing
- Transformation
- Policy evaluation
- Event application
- Collection processing

Use:

- Pure functions
- Referential transparency
- Immutable values
- Function composition
- Higher-order functions
- Pipelines
- Pattern matching
- Explicit dependencies

## Object-oriented techniques

Prefer for:

- Identity
- Lifecycle
- Encapsulation
- Aggregates
- State transitions
- Polymorphic domain behavior

## Declarative techniques

Prefer for:

- Queries
- Schemas
- Rules
- Infrastructure definitions
- Mapping
- Pipelines
- Policy composition

## Modern constructs

Use when supported naturally:

- Algebraic data types
- Discriminated unions
- Sealed types
- Option/Maybe
- Result/Either
- Exhaustive pattern matching
- Records/data classes
- Immutable collections
- Async/await
- Structured concurrency
- Actors or message passing
- Streams and backpressure
- Lambdas
- Closures
- Currying and partial application where clarity improves
- Fluent APIs only when side effects remain obvious

Avoid hidden time, randomness, environment reads, and global state inside business logic. Inject them.
