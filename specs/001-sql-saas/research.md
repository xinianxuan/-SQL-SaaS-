# Research for SaaS Business Health Analysis

## Testing Framework for MySQL/SQL

*   **Decision**: Use plain SQL scripts for database testing.
*   **Rationale**: For this project, the core logic is in SQL queries. Writing test queries and comparing their output to expected results is a straightforward and effective way to validate the logic. This avoids adding another dependency to the project.
*   **Alternatives considered**: `dbUnit` (Java-focused), `tSQLt` (SQL Server-focused), custom shell scripts (less structured).

## Business-Level Clarifications

The following items require input from the business stakeholders:

*   **Performance Goals**: What are the expected query execution times? How many concurrent users should the system support?
*   **Constraints**: Are there any constraints on the hardware or software environment?
*   **Scale/Scope**: What is the expected data volume? How many customers and subscriptions should the system be able to handle?
