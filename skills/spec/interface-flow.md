# API contract, DB design

- **Written as:** a tech lead who fixes the contract between teams.
- **Readers:** devs of the calling side and of the providing side, QA. They know REST and databases, and do not know the other side's code yet.
- **Used to:** let both sides code and mock in parallel. Therefore every field and every error that the other side must handle has to be present.

**Input:** the SRS or BD of the feature that uses it, or the requirements the user states in the conversation; the glossary and domain model of the SRD; the SAD if there is one. For APIs and tables that are already running, read the real code and schema. If the feature is `implemented` but its code or schema cannot be found: still write a `draft` and ask the user at the gate, because the design may differ from the real tables.

**Scope:** design only the APIs and tables that are requested or that the BD needs. Open Questions of all APIs are recorded in `index.md`, and those of all tables in `erd.md`.

**Already `implemented`:** do not edit it to design a new change (`docs-conventions.md` § 4).

## API: `interfaces/contracts/api/{service}/`

- `index.md`: common conventions of the service (base path, authentication, error format, pagination, versioning). The API files do not repeat them.
- `{api-name}.md`: one file per API, named after the action, e.g. `create-leave-request.md`. The first line of `read_when` states the method and path in backticks, because the table in `index.md` is generated from it and the script treats `{id}` outside backticks as a placeholder.
- `{service}` is the service that provides the API, not the calling side.
- If the API already has an OpenAPI file generated from code, link to it instead of the field table; do not copy it.

**Acceptance criteria:**

- Every field has a type, whether it is required, and its constraints. Business constraints cite the BR.
- Every error has an HTTP status, an error code and the condition under which it occurs. Shared codes come from `common-spec/error-codes.md`.
- Every API that writes data states clearly what the result is when it is called a second time.
- The permission needed to call it is stated, per the permission matrix of the SRD.

## DB: `interfaces/databases/{database}/`

- `erd.md`: relationships between tables and common conventions (audit columns, soft delete, ID type, time zone).
- `tables/{table_name}.md`: one file per table. Columns that follow the common conventions do not need to be explained again.
- The ERD also draws tables that do not really exist yet, and lists them below the diagram: "Not in the DB yet: `leave_requests`"; `develop` removes the name from this line when closing the change.
- For a foreign key that points to a table that has not been designed yet: write the table name and the expected key type together with an Open Question; do not design that additional table on your own.

**Acceptance criteria:**

- Table and column names follow the glossary and the conventions in `erd.md`.
- Every column has a type, nullability and meaning. A status column lists all its values or cites `code-master.md`.
- Every index states the query it serves; every foreign key states its behavior on delete.
- Every data field that the SRS requires to be stored has a corresponding column.
- Columns that contain personal or sensitive data are marked.
