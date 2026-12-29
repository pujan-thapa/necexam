> Source: https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-dbms/set-1.md
> What: Computer book ch.7 — DBMS MCQ set 1
> Date: unknown

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/7.-data-structures-and-algorithm-database-system-and-operating-system/mcqs/mcqs-on-dbms/set-1.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# set-1

#### 1. Which of the following is a property of a relational database?

1. Data is stored in tables
2. Data is stored in a hierarchical structure
3. Data is stored in a network structure
4. Data is stored in a linked list

<details>

<summary>Show me the answer</summary>

**Answer:** 1. Data is stored in tables

**What this question is asking:** Which storage structure defines a relational database.

**The one fact/formula you need:** Relational database = data stored in TABLES (relations) of rows and columns — not trees, networks, or lists.

**Steps:**
1. "Relational" means rows are related through tables; each table = rows (records) + columns (fields).
2. Hierarchical and network models are different, older database designs; a linked list is a programming structure.
3. Data is stored in tables → option 1.

**Trap:** "Hierarchical structure" (option 2) is a real database model — just not the relational one.

</details>

#### 2. What is the primary key in a relational database?

1. A key that uniquely identifies each record in a table
2. A key that is used to join two tables
3. A key that is used to sort records in a table
4. A key that is used to encrypt data in a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A key that uniquely identifies each record in a table

**What this question is asking:** What job a primary key does in a table.

**The one fact/formula you need:** Primary key = the column (or set of columns) that UNIQUELY identifies every row — no duplicates, no NULLs allowed.

**Steps:**
1. Every record must be individually addressable; the PK gives each row a unique identity.
2. Joining tables relies on FOREIGN keys; sorting and encryption have nothing to do with keys.
3. Uniquely identifies each record → option 1.

**Trap:** "Used to join two tables" (option 2) — the PK does participate in joins through FKs, but its defining job is unique identification of rows.

</details>

#### 3. What is the purpose of a foreign key in a relational database?

1. To uniquely identify each record in a table
2. To establish a relationship between two tables
3. To sort records in a table
4. To encrypt data in a table

<details>

<summary>Show me the answer</summary>

**Answer:** 2. To establish a relationship between two tables

**What this question is asking:** Why a foreign key exists.

**The one fact/formula you need:** Foreign key = a column that points to the primary key of another table — it LINKS two tables and enforces referential integrity.

**Steps:**
1. The FK value in the child table must exist in the parent table's PK (or be NULL).
2. That rule is what makes the relationship between the tables enforceable.
3. Establishes a relationship between two tables → option 2.

**Trap:** "Uniquely identify each record" (option 1) is the PRIMARY key's job — a foreign key does NOT need to be unique.

</details>

#### 4. What is normalization in a relational database?

1. The process of organizing data to reduce redundancy and improve data integrity
2. The process of encrypting data to ensure security
3. The process of sorting data in a specific order
4. The process of compressing data to save storage space

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The process of organizing data to reduce redundancy and improve data integrity

**What this question is asking:** What normalization means in database design.

**The one fact/formula you need:** Normalization = organizing tables to REDUCE REDUNDANCY (duplicate data) and improve integrity, by splitting large tables and defining relationships.

**Steps:**
1. Repeated data wastes space and causes update anomalies (change one copy, forget the others).
2. Normalization decomposes tables through the normal forms: 1NF, 2NF, 3NF, BCNF.
3. Reduces redundancy and improves integrity → option 1.

**Trap:** Encryption, sorting, and compression are security/performance tricks — none of them is normalization.

</details>

#### 5. What is the first normal form (1NF) in database normalization?

1. A table that contains no repeating groups or arrays
2. A table that has a composite primary key
3. A table that has no foreign keys
4. A table that is fully normalized

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A table that contains no repeating groups or arrays

**What this question is asking:** The rule that defines First Normal Form.

**The one fact/formula you need:** 1NF = NO REPEATING GROUPS: every cell holds a single (atomic) value, and no column stores lists/arrays.

**Steps:**
1. A column holding several values in one cell (e.g., a list of phone numbers) violates 1NF.
2. Fix: split so each atomic value gets its own row.
3. No repeating groups or arrays → option 1.

**Trap:** "Composite primary key" (option 2) — 1NF says nothing about key shape; it is about atomicity of cells.

</details>

#### 6. What is the second normal form (2NF) in database normalization?

1. A table that is in 1NF and all non-key attributes are fully functionally dependent on the primary key
2. A table that has no foreign keys
3. A table that is fully normalized
4. A table that contains no repeating groups or arrays

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A table that is in 1NF and all non-key attributes are fully functionally dependent on the primary key

**What this question is asking:** The extra rule Second Normal Form adds on top of 1NF.

**The one fact/formula you need:** 2NF = 1NF + NO PARTIAL DEPENDENCY: every non-key attribute must depend on the FULL primary key (this matters only for composite keys).

**Steps:**
1. Start in 1NF (all cells atomic).
2. Check: does any non-key attribute depend on just PART of a composite key? If yes, move it to its own table.
3. Fully functionally dependent on the whole PK → option 1.

**Trap:** "No repeating groups" (option 4) is the 1NF rule — 2NF goes one step further and attacks partial dependencies.

</details>

#### 7. What is the third normal form (3NF) in database normalization?

1. A table that is in 2NF and has no transitive dependencies
2. A table that has no foreign keys
3. A table that is fully normalized
4. A table that contains no repeating groups or arrays

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A table that is in 2NF and has no transitive dependencies

**What this question is asking:** The extra rule Third Normal Form adds on top of 2NF.

**The one fact/formula you need:** 3NF = 2NF + NO TRANSITIVE DEPENDENCY: non-key attributes must depend only on the primary key, not on other non-key attributes.

**Steps:**
1. Start in 2NF (full dependency on the PK).
2. Hunt chains: PK → A → B means B transitively depends on the PK — split B into its own table.
3. No transitive dependencies → option 1.

**Trap:** "No repeating groups" (option 4) is again the 1NF rule; 3NF's enemy is the transitive chain, not repetition.

</details>

#### 8. What is Boyce-Codd Normal Form (BCNF)?

1. A table that is in 3NF and every determinant is a candidate key
2. A table that has no foreign keys
3. A table that is fully normalized
4. A table that contains no repeating groups or arrays

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A table that is in 3NF and every determinant is a candidate key

**What this question is asking:** The rule Boyce-Codd Normal Form enforces.

**The one fact/formula you need:** BCNF = every DETERMINANT is a candidate key: whenever A → B holds (A determines B), A must be a candidate key.

**Steps:**
1. A determinant is anything that functionally determines other attributes.
2. BCNF is stricter than 3NF — it also kills dependencies whose determinant is not a candidate key.
3. Every determinant is a candidate key → option 1.

**Trap:** "Fully normalized" (option 3) is vague filler — BCNF has one precise test: determinants must be candidate keys.

</details>

#### 9. What is the purpose of an index in a database?

1. To speed up data retrieval operations
2. To encrypt data for security
3. To sort data in a specific order
4. To compress data to save storage space

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To speed up data retrieval operations

**What this question is asking:** Why databases create indexes.

**The one fact/formula you need:** Index = a lookup structure (like the index at the back of a book) that SPEEDS UP data retrieval — at the cost of extra storage and slower writes.

**Steps:**
1. Without an index, a search must scan every row (full table scan).
2. An index (typically a B-tree) lets the database jump straight to the matching rows.
3. Speed up retrieval → option 1.

**Trap:** "Sort data in a specific order" (option 3) — an index keeps entries sorted internally, but its PURPOSE is fast lookup, not sorting for the user.

</details>

#### 10. What is the time complexity of searching for a record in a table with a B-tree index?

1. O(log n)
2. O(n)
3. O(n log n)
4. O(1)

<details>

<summary>Show me the answer</summary>

**Answer:** 1. O(log n)

**What this question is asking:** How fast a search is on a B-tree index.

**The one fact/formula you need:** B-tree search = O(log n) — each step down the tree eliminates a large fraction of the remaining rows.

**Steps:**
1. A B-tree stays balanced, so its height grows only as the log of the record count.
2. Search follows one root-to-leaf path: about log n comparisons.
3. O(log n) → option 1.

**Trap:** O(1) (option 4) would mean instant lookup regardless of size — that is a HASH lookup, not a B-tree walk.

</details>

#### 11. What is a composite key in a relational database?

1. A key that consists of two or more columns to uniquely identify a record
2. A key that is used to join two tables
3. A key that is used to sort records in a table
4. A key that is used to encrypt data in a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A key that consists of two or more columns to uniquely identify a record

**What this question is asking:** What makes a key "composite".

**The one fact/formula you need:** Composite key = a key built from TWO OR MORE columns that TOGETHER uniquely identify a row (no single column does it alone).

**Steps:**
1. Example: (student_id, course_id) together identifies one enrollment row.
2. Either column alone repeats across many rows — only the combination is unique.
3. Two or more columns → option 1.

**Trap:** "Used to join two tables" (option 2) describes a FOREIGN key's role, not a composite key.

</details>

#### 12. What is a candidate key in a relational database?

1. A column or set of columns that can uniquely identify a record in a table
2. A key that is used to join two tables
3. A key that is used to sort records in a table
4. A key that is used to encrypt data in a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A column or set of columns that can uniquely identify a record in a table

**What this question is asking:** What a candidate key is.

**The one fact/formula you need:** Candidate key = any column (or set) that CAN uniquely identify a row; the DBMS picks ONE of them to be the primary key.

**Steps:**
1. A table can have several candidate keys (e.g., employee_id and email are both unique).
2. Exactly one is chosen as the PK; the others remain candidate keys.
3. A column or set that can uniquely identify a record → option 1.

**Trap:** Don't swap it with PRIMARY key — every primary key is a candidate key, but not every candidate key is the primary key.

</details>

#### 13. What is the difference between a primary key and a unique key?

1. A primary key cannot contain NULL values, while a unique key can contain one NULL value
2. A primary key is used to join tables, while a unique key is used to sort records
3. A primary key is automatically indexed, while a unique key is not
4. A primary key can contain duplicate values, while a unique key cannot

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A primary key cannot contain NULL values, while a unique key can contain one NULL value

**What this question is asking:** The real difference between a primary key and a unique key.

**The one fact/formula you need:** PK = unique + NOT NULL + only ONE per table; UNIQUE key = unique but ALLOWS one NULL, and a table can have many.

**Steps:**
1. Both constraints forbid duplicate values.
2. The NULL rule differs: a PK column can never be NULL; a unique column may hold one NULL (because NULL never equals NULL).
3. PK cannot contain NULL, unique can hold one → option 1.

**Trap:** Option 4 reverses reality — a primary key ABSOLUTELY cannot contain duplicates; that is its whole purpose.

</details>

#### 14. What is a foreign key constraint in a relational database?

1. A constraint that ensures referential integrity between two tables
2. A constraint that ensures all values in a column are unique
3. A constraint that ensures all values in a column are not NULL
4. A constraint that ensures data is encrypted

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A constraint that ensures referential integrity between two tables

**What this question is asking:** What a foreign key constraint enforces.

**The one fact/formula you need:** Referential integrity = a foreign key value must match an existing primary key value in the referenced table (or be NULL).

**Steps:**
1. The constraint blocks INSERT/UPDATE that would create an orphan reference.
2. It ties the child table to the parent table's PK.
3. Ensures referential integrity between two tables → option 1.

**Trap:** "All values unique" (option 2) is the UNIQUE constraint and "not NULL" (option 3) is NOT NULL — a foreign key is about CROSS-TABLE consistency.

</details>

#### 15. What is a self-referencing foreign key?

1. A foreign key that references the primary key of the same table
2. A foreign key that references the primary key of another table
3. A foreign key that is used to sort records in a table
4. A foreign key that is used to encrypt data in a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A foreign key that references the primary key of the same table

**What this question is asking:** What a self-referencing foreign key is.

**The one fact/formula you need:** Self-referencing FK = a foreign key that points to the primary key of the SAME table — used for hierarchies (manager → employee).

**Steps:**
1. The table plays two roles at once: parent and child.
2. Classic example: an Employees table whose manager_id column references its own employee_id.
3. References the PK of the same table → option 1.

**Trap:** Option 2 describes a NORMAL foreign key between two different tables — "self-referencing" means the same table.

</details>

#### 16. What is a join in SQL?

1. A clause used to combine rows from two or more tables based on a related column
2. A clause used to sort records in a table
3. A clause used to encrypt data in a table
4. A clause used to delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A clause used to combine rows from two or more tables based on a related column

**What this question is asking:** What a JOIN does in SQL.

**The one fact/formula you need:** Join = combining ROWS from two or more tables into one result, based on a RELATED column (typically FK = PK).

**Steps:**
1. Related data is stored in separate tables; a join stitches the matching rows back together.
2. Main types: INNER, LEFT, RIGHT, FULL, and CROSS joins.
3. Combine rows from two or more tables → option 1.

**Trap:** Sorting (option 2) is ORDER BY's job — a join MERGES rows, it does not arrange them.

</details>

#### 17. What is an INNER JOIN in SQL?

1. A join that returns only the rows that have matching values in both tables
2. A join that returns all rows from the left table and the matched rows from the right table
3. A join that returns all rows from the right table and the matched rows from the left table
4. A join that returns all rows from both tables, with NULLs where there are no matches

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A join that returns only the rows that have matching values in both tables

**What this question is asking:** What an INNER JOIN returns.

**The one fact/formula you need:** INNER JOIN = ONLY the rows that have matching values in BOTH tables — unmatched rows are dropped entirely.

**Steps:**
1. Apply the join condition across the two tables.
2. Keep only the pairs where the condition is true; everything else vanishes.
3. Rows with matches in both tables → option 1.

**Trap:** Options 2-4 describe LEFT/RIGHT/FULL joins — those keep unmatched rows with NULLs; INNER keeps nothing extra.

</details>

#### 18. What is a LEFT JOIN in SQL?

1. A join that returns all rows from the left table and the matched rows from the right table
2. A join that returns only the rows that have matching values in both tables
3. A join that returns all rows from the right table and the matched rows from the left table
4. A join that returns all rows from both tables, with NULLs where there are no matches

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A join that returns all rows from the left table and the matched rows from the right table

**What this question is asking:** What a LEFT JOIN returns.

**The one fact/formula you need:** LEFT JOIN = ALL rows of the LEFT table + the matching rows from the right table; unmatched right columns become NULL.

**Steps:**
1. The left table is guaranteed to appear completely.
2. Where the right table has no match, its columns are filled with NULL.
3. All left rows plus matched right rows → option 1.

**Trap:** Option 2 is the INNER JOIN, which DROPS unmatched left rows — a LEFT JOIN never drops left-table rows.

</details>

#### 19. What is a RIGHT JOIN in SQL?

1. A join that returns all rows from the right table and the matched rows from the left table
2. A join that returns only the rows that have matching values in both tables
3. A join that returns all rows from the left table and the matched rows from the right table
4. A join that returns all rows from both tables, with NULLs where there are no matches

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A join that returns all rows from the right table and the matched rows from the left table

**What this question is asking:** What a RIGHT JOIN returns.

**The one fact/formula you need:** RIGHT JOIN = ALL rows of the RIGHT table + the matching rows from the left table; unmatched left columns become NULL.

**Steps:**
1. Mirror image of the LEFT JOIN — the right table is the guaranteed one.
2. Left-table columns with no match are filled with NULL.
3. All right rows plus matched left rows → option 1.

**Trap:** Option 3 is the LEFT JOIN — read the option wording carefully; "RIGHT" means the RIGHT table survives in full.

</details>

#### 20. What is a FULL JOIN in SQL?

1. A join that returns all rows from both tables, with NULLs where there are no matches
2. A join that returns only the rows that have matching values in both tables
3. A join that returns all rows from the left table and the matched rows from the right table
4. A join that returns all rows from the right table and the matched rows from the left table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A join that returns all rows from both tables, with NULLs where there are no matches

**What this question is asking:** What a FULL JOIN returns.

**The one fact/formula you need:** FULL JOIN = ALL rows from BOTH tables, with NULLs wherever one side has no match (it is LEFT join union RIGHT join).

**Steps:**
1. Take every matched pair (like INNER) — but also keep every unmatched row from each side.
2. Missing-side columns are filled with NULL.
3. All rows from both tables, NULLs where no match → option 1.

**Trap:** INNER (option 2) drops unmatched rows from BOTH sides — FULL is the "keep everything" extreme.

</details>

#### 21. What is a Cartesian product in SQL?

1. The result of a CROSS JOIN, which combines each row of the first table with each row of the second table
2. The result of an INNER JOIN, which combines only matching rows from both tables
3. The result of a LEFT JOIN, which combines all rows from the left table with matching rows from the right table
4. The result of a RIGHT JOIN, which combines all rows from the right table with matching rows from the left table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. The result of a CROSS JOIN, which combines each row of the first table with each row of the second table

**What this question is asking:** What a Cartesian product is in SQL.

**The one fact/formula you need:** Cartesian product = CROSS JOIN: EVERY row of table 1 paired with EVERY row of table 2 → (rows in A) × (rows in B) result rows.

**Steps:**
1. There is no join condition — all combinations are generated blindly.
2. Example: 3 rows × 4 rows = 12 result rows.
3. CROSS JOIN combines each row with each row → option 1.

**Trap:** INNER JOIN (option 2) keeps only MATCHING pairs — the Cartesian product keeps ALL pairs, which is why it is usually avoided.

</details>

#### 22. What is a subquery in SQL?

1. A query nested inside another query
2. A query that returns all rows from a table
3. A query that sorts records in a table
4. A query that encrypts data in a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A query nested inside another query

**What this question is asking:** What a subquery is.

**The one fact/formula you need:** Subquery = a QUERY NESTED INSIDE another query (inside SELECT, WHERE, INSERT, UPDATE, or DELETE).

**Steps:**
1. The inner query usually runs first and feeds its result to the outer query.
2. Example: SELECT ... WHERE salary > (SELECT AVG(salary) FROM employees).
3. A query nested inside another query → option 1.

**Trap:** A subquery is not a standalone report — it exists only to serve the outer query that contains it.

</details>

#### 23. What is a correlated subquery in SQL?

1. A subquery that depends on the outer query for its values
2. A subquery that returns all rows from a table
3. A subquery that sorts records in a table
4. A subquery that encrypts data in a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A subquery that depends on the outer query for its values

**What this question is asking:** What makes a subquery "correlated".

**The one fact/formula you need:** Correlated subquery = one that REFERENCES columns of the outer query, so it must be executed ONCE PER ROW of the outer query.

**Steps:**
1. The inner query's meaning depends on the current outer row's values.
2. It cannot run once and be reused — it re-executes for every outer row.
3. Depends on the outer query for its values → option 1.

**Trap:** A normal (uncorrelated) subquery runs once, independently — "correlated" means it is tied to the outer query's current row.

</details>

#### 24. What is a view in SQL?

1. A virtual table based on the result set of an SQL query
2. A physical table that stores data
3. A table that is used to sort records
4. A table that is used to encrypt data

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A virtual table based on the result set of an SQL query

**What this question is asking:** What a view is in SQL.

**The one fact/formula you need:** View = a VIRTUAL table — a saved query definition; it shows data from base tables but stores no data of its own.

**Steps:**
1. CREATE VIEW stores a SELECT statement under a name.
2. Querying the view runs that query against the underlying tables.
3. A virtual table based on a query's result set → option 1.

**Trap:** "Physical table that stores data" (option 2) is a BASE table — a view is just a saved query (materialized views are the exception, not the default).

</details>

#### 25. What is a stored procedure in SQL?

1. A precompiled collection of SQL statements that can be executed as a single unit
2. A table that stores data
3. A table that is used to sort records
4. A table that is used to encrypt data

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A precompiled collection of SQL statements that can be executed as a single unit

**What this question is asking:** What a stored procedure is.

**The one fact/formula you need:** Stored procedure = SQL statements SAVED IN THE DATABASE that are precompiled and executed as a single callable unit.

**Steps:**
1. The code lives on the server, not inside the application.
2. It is compiled once and reused by later calls — faster and safer than sending raw SQL each time.
3. Precompiled collection executed as one unit → option 1.

**Trap:** Options 2-4 are all "tables" — a procedure is stored CODE (logic), not a data structure.

</details>

#### 26. What is a trigger in SQL?

1. A database object that automatically executes a set of SQL statements when a specific event occurs
2. A table that stores data
3. A table that is used to sort records
4. A table that is used to encrypt data

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A database object that automatically executes a set of SQL statements when a specific event occurs

**What this question is asking:** What a trigger does.

**The one fact/formula you need:** Trigger = code that fires AUTOMATICALLY when a specific EVENT occurs on a table (INSERT, UPDATE, DELETE) — nobody calls it directly.

**Steps:**
1. You define it once: WHEN this event happens, run these statements.
2. The DBMS fires it on every matching event automatically.
3. Automatically executes when a specific event occurs → option 1.

**Trap:** A stored procedure must be CALLED by name — a trigger fires ITSELF when its event happens.

</details>

#### 27. What is a transaction in SQL?

1. A sequence of operations performed as a single logical unit of work
2. A table that stores data
3. A table that is used to sort records
4. A table that is used to encrypt data

<details>

<summary>Show me the answer</summary>

**Answer:** 1. A sequence of operations performed as a single logical unit of work

**What this question is asking:** What a transaction is.

**The one fact/formula you need:** Transaction = a group of operations treated as ONE logical unit — either ALL succeed (commit) or NONE take effect (rollback). This is atomicity.

**Steps:**
1. Example: a money transfer = debit one account + credit another — both or neither.
2. COMMIT makes the unit permanent; ROLLBACK erases it entirely.
3. A sequence of operations as a single logical unit → option 1.

**Trap:** A transaction is not a table or storage object (options 2-4) — it is a UNIT OF WORK defined by the ACID properties.

</details>

#### 28. What is the purpose of the COMMIT statement in SQL?

1. To save the changes made during the current transaction
2. To undo the changes made during the current transaction
3. To start a new transaction
4. To encrypt data in a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To save the changes made during the current transaction

**What this question is asking:** What the COMMIT statement does.

**The one fact/formula you need:** COMMIT = permanently SAVE all changes of the current transaction — after it, they can never be rolled back.

**Steps:**
1. Changes are held only tentatively until COMMIT.
2. COMMIT writes them permanently into the database.
3. Saves the changes made during the transaction → option 1.

**Trap:** "Undo the changes" (option 2) is ROLLBACK — the exact opposite; COMMIT is the "keep it" button.

</details>

#### 29. What is the purpose of the ROLLBACK statement in SQL?

1. To undo the changes made during the current transaction
2. To save the changes made during the current transaction
3. To start a new transaction
4. To encrypt data in a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To undo the changes made during the current transaction

**What this question is asking:** What the ROLLBACK statement does.

**The one fact/formula you need:** ROLLBACK = UNDO everything done in the current uncommitted transaction, restoring the database to its state before the transaction began.

**Steps:**
1. Used after an error, or when the user cancels mid-operation.
2. All changes since the start (or last savepoint) are erased.
3. Undoes the changes made during the transaction → option 1.

**Trap:** Option 2 is COMMIT — remember: ROLL the changes BACK = undo; COMMIT = make permanent.

</details>

#### 30. What is the purpose of the SAVEPOINT statement in SQL?

1. To set a point within a transaction to which you can later roll back
2. To save the changes made during the current transaction
3. To undo the changes made during the current transaction
4. To encrypt data in a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To set a point within a transaction to which you can later roll back

**What this question is asking:** What a SAVEPOINT is for.

**The one fact/formula you need:** SAVEPOINT = a MARKER inside a transaction; you can roll back TO it later without losing the work done before it.

**Steps:**
1. One transaction can contain several savepoints.
2. ROLLBACK TO savepoint undoes only the part after the marker.
3. A point within a transaction to roll back to → option 1.

**Trap:** SAVEPOINT does not SAVE changes permanently (that is COMMIT) — it just names a spot you can undo back to.

</details>

#### 31. What is the purpose of the GRANT statement in SQL?

1. To give specific privileges to a user or role
2. To revoke specific privileges from a user or role
3. To encrypt data in a table
4. To sort records in a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To give specific privileges to a user or role

**What this question is asking:** What the GRANT statement does.

**The one fact/formula you need:** GRANT = GIVES privileges (SELECT, INSERT, UPDATE, DELETE, ...) to a user or role on database objects.

**Steps:**
1. Privileges control WHO can do WHAT on WHICH objects.
2. Standard form: GRANT SELECT ON table TO user.
3. Gives specific privileges to a user or role → option 1.

**Trap:** Option 2 is REVOKE — the opposite direction (taking privileges away); GRANT gives.

</details>

#### 32. What is the purpose of the REVOKE statement in SQL?

1. To revoke specific privileges from a user or role
2. To give specific privileges to a user or role
3. To encrypt data in a table
4. To sort records in a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To revoke specific privileges from a user or role

**What this question is asking:** What the REVOKE statement does.

**The one fact/formula you need:** REVOKE = TAKES AWAY privileges that were previously granted to a user or role.

**Steps:**
1. Used when access must be removed (staff leaves, policy changes).
2. REVOKE ... ON table FROM user undoes an earlier GRANT.
3. Revokes specific privileges from a user or role → option 1.

**Trap:** Option 2 is GRANT — REVOKE removes, GRANT gives; read the direction carefully.

</details>

#### 33. What is the purpose of the UNION operator in SQL?

1. To combine the result sets of two or more SELECT statements into a single result set
2. To sort the result set of a SELECT statement
3. To encrypt the result set of a SELECT statement
4. To delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To combine the result sets of two or more SELECT statements into a single result set

**What this question is asking:** What the UNION operator does.

**The one fact/formula you need:** UNION = stacks the result sets of two or more SELECTs into ONE result (same column count and types); duplicate rows are removed.

**Steps:**
1. Every SELECT must return the same column structure.
2. Results are concatenated vertically, then duplicates are eliminated.
3. Combines result sets into a single result → option 1.

**Trap:** UNION combines ROWS vertically — it does not put COLUMNS side by side (that is a JOIN).

</details>

#### 34. What is the difference between UNION and UNION ALL in SQL?

1. UNION removes duplicate rows, while UNION ALL includes all rows, including duplicates
2. UNION includes all rows, including duplicates, while UNION ALL removes duplicate rows
3. UNION sorts the result set, while UNION ALL does not sort the result set
4. UNION encrypts the result set, while UNION ALL does not encrypt the result set

<details>

<summary>Show me the answer</summary>

**Answer:** 1. UNION removes duplicate rows, while UNION ALL includes all rows, including duplicates

**What this question is asking:** The difference between UNION and UNION ALL.

**The one fact/formula you need:** UNION = removes duplicate rows; UNION ALL = keeps EVERY row including duplicates (and runs faster, since no dedup work is done).

**Steps:**
1. Both stack result sets of compatible SELECTs.
2. The only difference is de-duplication.
3. UNION dedupes; UNION ALL keeps all rows → option 1.

**Trap:** Option 2 FLIPS the two — remember: ALL means "keep all rows", so duplicates stay.

</details>

#### 35. What is the purpose of the GROUP BY clause in SQL?

1. To group rows that have the same values in specified columns into summary rows
2. To sort the result set of a SELECT statement
3. To encrypt the result set of a SELECT statement
4. To delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To group rows that have the same values in specified columns into summary rows

**What this question is asking:** What the GROUP BY clause does.

**The one fact/formula you need:** GROUP BY = collapses rows that share values in the given columns into ONE summary row per group — used with aggregates (COUNT, SUM, AVG).

**Steps:**
1. Rows with the same group-key value are gathered together.
2. Each group produces one output row, usually an aggregate value.
3. Groups rows with same values into summary rows → option 1.

**Trap:** ORDER BY only ARRANGES rows; GROUP BY MERGES them into summaries — different jobs entirely.

</details>

#### 36. What is the purpose of the HAVING clause in SQL?

1. To filter groups based on a specified condition
2. To sort the result set of a SELECT statement
3. To encrypt the result set of a SELECT statement
4. To delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To filter groups based on a specified condition

**What this question is asking:** What the HAVING clause does.

**The one fact/formula you need:** HAVING = filters GROUPS after GROUP BY has aggregated them — WHERE filters individual rows BEFORE grouping.

**Steps:**
1. WHERE applies first, row by row.
2. GROUP BY then forms the groups.
3. HAVING then drops groups failing the condition, e.g., HAVING COUNT(*) > 5.
4. Filters groups based on a condition → option 1.

**Trap:** An aggregate condition in WHERE (WHERE COUNT(*) ...) is invalid — conditions on GROUPS must go in HAVING.

</details>

#### 37. What is the purpose of the ORDER BY clause in SQL?

1. To sort the result set of a SELECT statement
2. To group rows that have the same values in specified columns into summary rows
3. To encrypt the result set of a SELECT statement
4. To delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To sort the result set of a SELECT statement

**What this question is asking:** What the ORDER BY clause does.

**The one fact/formula you need:** ORDER BY = sorts the final result set by one or more columns, ascending (default) or descending.

**Steps:**
1. It runs after the rows are selected (and after GROUP BY, if present).
2. ORDER BY col ASC/DESC decides the arrangement.
3. Sorts the result set of a SELECT → option 1.

**Trap:** GROUP BY (option 2) SUMMARIZES rows; ORDER BY only puts them in order — no data is merged or removed.

</details>

#### 38. What is the purpose of the DISTINCT keyword in SQL?

1. To eliminate duplicate rows from the result set of a SELECT statement
2. To group rows that have the same values in specified columns into summary rows
3. To encrypt the result set of a SELECT statement
4. To delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To eliminate duplicate rows from the result set of a SELECT statement

**What this question is asking:** What the DISTINCT keyword does.

**The one fact/formula you need:** DISTINCT = removes duplicate ROWS from a SELECT's result so each returned row is unique.

**Steps:**
1. SELECT DISTINCT col drops repeated values of col.
2. It applies to the whole selected row combination.
3. Eliminates duplicate rows from the result → option 1.

**Trap:** DISTINCT does not DELETE rows from the table (option 4) — it only hides duplicates in the OUTPUT.

</details>

#### 39. What is the purpose of the LIMIT clause in SQL?

1. To restrict the number of rows returned by a SELECT statement
2. To group rows that have the same values in specified columns into summary rows
3. To encrypt the result set of a SELECT statement
4. To delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To restrict the number of rows returned by a SELECT statement

**What this question is asking:** What the LIMIT clause does.

**The one fact/formula you need:** LIMIT = caps the NUMBER of rows a SELECT returns — the standard tool for pagination ("top 10", "next 20").

**Steps:**
1. The query still finds all matches, but only the first N rows are returned.
2. Common in apps: LIMIT 10 OFFSET 20 for page 3 of size 10.
3. Restricts the number of rows returned → option 1.

**Trap:** LIMIT does not filter WHICH rows match by content — it just cuts the result short (that is WHERE's job).

</details>

#### 40. What is the purpose of the OFFSET clause in SQL?

1. To skip a specified number of rows before returning the result set
2. To group rows that have the same values in specified columns into summary rows
3. To encrypt the result set of a SELECT statement
4. To delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To skip a specified number of rows before returning the result set

**What this question is asking:** What the OFFSET clause does.

**The one fact/formula you need:** OFFSET = skips a number of rows before returning results — pairs with LIMIT for pagination (page 3 = OFFSET 20 LIMIT 10).

**Steps:**
1. The engine walks past the skipped rows silently.
2. LIMIT then decides how many of the remaining rows to return.
3. Skips a specified number of rows before returning → option 1.

**Trap:** OFFSET does not delete or hide anything from the table — it only starts the OUTPUT later in the sequence.

</details>

#### 41. What is the purpose of the LIKE operator in SQL?

1. To search for a specified pattern in a column
2. To group rows that have the same values in specified columns into summary rows
3. To encrypt the result set of a SELECT statement
4. To delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To search for a specified pattern in a column

**What this question is asking:** What the LIKE operator does.

**The one fact/formula you need:** LIKE = pattern matching on text with wildcards: % matches any run of characters, _ matches exactly one character.

**Steps:**
1. Put the pattern in a WHERE clause: WHERE name LIKE 'A%'.
2. 'A%' = names starting with A; '_o%' = any single character then "o" then anything.
3. Searches for a specified pattern in a column → option 1.

**Trap:** = (equality) matches the WHOLE string exactly — LIKE is for partial/pattern matching, not exact values.

</details>

#### 42. What is the purpose of the IN operator in SQL?

1. To specify multiple values in a WHERE clause
2. To group rows that have the same values in specified columns into summary rows
3. To encrypt the result set of a SELECT statement
4. To delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To specify multiple values in a WHERE clause

**What this question is asking:** What the IN operator does.

**The one fact/formula you need:** IN = checks whether a value matches ANY value in a LIST (or subquery result) — shorthand for a chain of ORs.

**Steps:**
1. WHERE col IN ('a','b','c') is the same as col = 'a' OR col = 'b' OR col = 'c'.
2. It also works with subqueries: WHERE id IN (SELECT ...).
3. Specifies multiple values in a WHERE clause → option 1.

**Trap:** IN is not BETWEEN — IN tests membership in a DISCRETE LIST; BETWEEN tests a continuous RANGE.

</details>

#### 43. What is the purpose of the BETWEEN operator in SQL?

1. To filter the result set within a specified range
2. To group rows that have the same values in specified columns into summary rows
3. To encrypt the result set of a SELECT statement
4. To delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To filter the result set within a specified range

**What this question is asking:** What the BETWEEN operator does.

**The one fact/formula you need:** BETWEEN = filters values inside a RANGE, INCLUSIVE of both endpoints: BETWEEN 10 AND 50 includes 10 and 50.

**Steps:**
1. WHERE col BETWEEN low AND high equals col >= low AND col <= high.
2. Works on numbers, dates, and text.
3. Filters the result within a specified range → option 1.

**Trap:** Remember BETWEEN is INCLUSIVE — BETWEEN 1 AND 10 covers 1..10, not 2..9.

</details>

#### 44. What is the purpose of the IS NULL operator in SQL?

1. To check if a column contains NULL values
2. To group rows that have the same values in specified columns into summary rows
3. To encrypt the result set of a SELECT statement
4. To delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To check if a column contains NULL values

**What this question is asking:** What IS NULL tests.

**The one fact/formula you need:** NULL means "no value / unknown", so = NULL never matches — you MUST write IS NULL to find missing values.

**Steps:**
1. NULL is not a value, so any = comparison with it returns "unknown" (no rows).
2. IS NULL (and IS NOT NULL) are the only correct tests.
3. Checks if a column contains NULL values → option 1.

**Trap:** WHERE col = NULL silently returns NOTHING — the single most common SQL beginner bug.

</details>

#### 45. What is the purpose of the IS NOT NULL operator in SQL?

1. To check if a column does not contain NULL values
2. To group rows that have the same values in specified columns into summary rows
3. To encrypt the result set of a SELECT statement
4. To delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To check if a column does not contain NULL values

**What this question is asking:** What IS NOT NULL tests.

**The one fact/formula you need:** IS NOT NULL = keeps only rows where the column HAS a value — it filters out missing/unknown entries.

**Steps:**
1. It is the exact mirror of IS NULL.
2. Used to exclude rows with missing data, e.g., WHERE email IS NOT NULL.
3. Checks the column does not contain NULL → option 1.

**Trap:** <> NULL or != NULL does NOT work — NULL comparisons are unknown, so only IS [NOT] NULL is valid.

</details>

#### 46. What is the purpose of the EXISTS operator in SQL?

1. To check if a subquery returns any rows
2. To group rows that have the same values in specified columns into summary rows
3. To encrypt the result set of a SELECT statement
4. To delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To check if a subquery returns any rows

**What this question is asking:** What the EXISTS operator tests.

**The one fact/formula you need:** EXISTS = true if the subquery returns AT LEAST ONE row — it checks existence, not values, and the engine can stop at the first match.

**Steps:**
1. WHERE EXISTS (subquery) keeps the outer rows for which the subquery finds something.
2. It does not care how many rows the subquery returns.
3. Checks if a subquery returns any rows → option 1.

**Trap:** EXISTS means "at least one row", not "all rows" or a count — use aggregate subqueries when you need amounts.

</details>

#### 47. What is the purpose of the NOT EXISTS operator in SQL?

1. To check if a subquery does not return any rows
2. To group rows that have the same values in specified columns into summary rows
3. To encrypt the result set of a SELECT statement
4. To delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To check if a subquery does not return any rows

**What this question is asking:** What NOT EXISTS tests.

**The one fact/formula you need:** NOT EXISTS = true when the subquery returns ZERO rows — the standard way to find records that LACK related data (anti-join).

**Steps:**
1. Keep the outer rows for which the subquery finds NOTHING.
2. Classic use: employees who have no assigned department.
3. Checks the subquery does not return any rows → option 1.

**Trap:** NOT EXISTS does not mean "the subquery is false" — it specifically means the subquery came back EMPTY.

</details>

#### 48. What is the purpose of the CASE statement in SQL?

1. To perform conditional logic in SQL queries
2. To group rows that have the same values in specified columns into summary rows
3. To encrypt the result set of a SELECT statement
4. To delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To perform conditional logic in SQL queries

**What this question is asking:** What the CASE statement does in SQL.

**The one fact/formula you need:** CASE = IF-THEN-ELSE logic INSIDE a query — it returns different values or labels depending on which condition a row satisfies.

**Steps:**
1. Form: CASE WHEN cond1 THEN r1 WHEN cond2 THEN r2 ELSE default END.
2. It is evaluated row by row inside SELECT, WHERE, ORDER BY, and more.
3. Performs conditional logic in queries → option 1.

**Trap:** CASE is not a loop or a stored program — it is an EXPRESSION that yields exactly one value per row.

</details>

#### 49. What is the purpose of the COALESCE function in SQL?

1. To return the first non-NULL value in a list of arguments
2. To group rows that have the same values in specified columns into summary rows
3. To encrypt the result set of a SELECT statement
4. To delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To return the first non-NULL value in a list of arguments

**What this question is asking:** What the COALESCE function does.

**The one fact/formula you need:** COALESCE(a, b, c, ...) = returns the FIRST argument that is NOT NULL — the standard default-substitution tool.

**Steps:**
1. Arguments are inspected left to right.
2. The first non-NULL one wins; if every argument is NULL, the result is NULL.
3. Returns the first non-NULL value in a list → option 1.

**Trap:** COALESCE does not count or replace ALL NULLs — it picks the FIRST non-NULL argument; supply one as a default if everything could be NULL.

</details>

#### 50. What is the purpose of the NULLIF function in SQL?

1. To return NULL if two expressions are equal, otherwise return the first expression
2. To group rows that have the same values in specified columns into summary rows
3. To encrypt the result set of a SELECT statement
4. To delete records from a table

<details>

<summary>Show me the answer</summary>

**Answer:** 1. To return NULL if two expressions are equal, otherwise return the first expression

**What this question is asking:** What the NULLIF function does.

**The one fact/formula you need:** NULLIF(a, b) = returns NULL if a = b, otherwise returns a — the classic trick to AVOID division by zero: x / NULLIF(y, 0).

**Steps:**
1. The two expressions are compared.
2. If equal → the result is NULL; if different → the result is the first expression.
3. Returns NULL when equal, else the first expression → option 1.

**Trap:** NULLIF is the opposite of COALESCE: NULLIF MANUFACTURES a NULL on equality; COALESCE HUNTS for a non-NULL value.

</details>
