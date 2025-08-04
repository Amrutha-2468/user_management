# Refactoring Changes Documentation

## Major Issues Identified

### 1. Critical Security Vulnerabilities

- **SQL Injection**: All endpoints used raw string formatting for SQL queries
- **Password Storage**: Plaintext passwords in database
- **Sensitive Data Exposure**: No encryption for credentials

### 2. Architectural Problems

- **Monolithic File**: All logic in single `app.py` file
- **Global State**: Shared database connection with thread safety issues
- **Hardcoded Config**: No environment variable support

### 3. Code Quality Issues

- **No Error Handling**: Missing proper HTTP status codes and error responses
- **Inconsistent Responses**: Mixed string and JSON formats
- **No Input Validation**: Missing validation for emails/passwords

## Changes Made and Justifications

### Security Improvements

| Change                     | Why                         | Impact                      |
| -------------------------- | --------------------------- | --------------------------- |
| Parameterized SQL queries  | Prevent SQL injection       | Critical security fix       |
| BCrypt password hashing    | Secure credential storage   | Requires password migration |
| Removed debug mode in prod | Prevent information leakage | Security hardening          |

### Architectural Changes

| Change            | Why                       | Implementation                         |
| ----------------- | ------------------------- | -------------------------------------- |
| Modular structure | Separation of concerns    | Created `models/`, `routes/`, `utils/` |
| Blueprint pattern | Better route organization | Isolated user routes                   |
| Config management | 12-factor app compliance  | Dedicated `config.py`                  |

### Code Quality Improvements

| Change                    | Files Affected | Benefit                   |
| ------------------------- | -------------- | ------------------------- |
| Consistent JSON responses | All routes     | Better API contracts      |
| Error handling middleware | `app.py`       | Cleaner error propagation |
| Type hints                | Model methods  | Better IDE support        |

## Assumptions and Trade-offs

1. **Database Choice**:

   - Kept SQLite for simplicity
   - Trade-off: Lacks connection pooling and advanced features

2. **Authentication**:

   - Implemented basic auth flow
   - Assumed JWT would be over-engineering for scope

3. **Testing**:

   - Added only critical path tests
   - Trade-off: Limited coverage for edge cases

4. **Migrations**:
   - Manual DB initialization
   - Assumed small user base for this exercise

## Future Improvements (Given More Time)

### Immediate Priorities

1. **Authentication**:

   - Implement JWT with refresh tokens
   - Add rate limiting to `/login`

2. **Database**:

   - Migrate to PostgreSQL
   - Implement Alembic migrations

3. **Testing**:
   - Add integration test suite
   - Security penetration tests

### Longer-Term Roadmap

1. **Infrastructure**:
   ```mermaid
   graph TD
     A[Containerize] --> B[Docker Compose]
     B --> C[CI/CD Pipeline]
     C --> D[K8s Deployment]
   ```
