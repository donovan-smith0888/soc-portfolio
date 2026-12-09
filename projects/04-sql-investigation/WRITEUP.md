# Project 4 — SQL Log Investigation

**Worksheets covered:**
- #1 — Apply filters to SQL queries (`Apply_filters_to_SQL_queries.pages`, 3 pages)

**Source:** Google Cybersecurity Professional Certificate coursework. All queries, results, and reasoning below are from the worksheet itself.

## Title / Tools / Scenario / What I did / What I found / What I'd do in a real SOC

**Tools:** SQL — `SELECT`, `FROM`, `WHERE`, `AND` / `OR` / `NOT`, `LIKE` with the `%` wildcard
**Scenario:** You are a security professional at a large organization. Part of your job is to investigate security issues to help keep the system secure. You recently discovered potential security issues involving login attempts and employee machines. Examine the organization's data in the `employees` and `log_in_attempts` tables, using SQL filters to retrieve records from different datasets and investigate.
**What I did:** I wrote six filtered queries, each narrowing the investigation one step further:

1. **After-hours failed login attempts** — the first and most urgent question:
   ```sql
   SELECT *
   FROM log_in_attempts
   WHERE login_time > '18:00' AND success = FALSE;
   ```
   All unsuccessful login attempts after office hours (after 18:00), where success is FALSE (or '0').
2. **Login attempts on specific dates** — suspicious events on 2022-05-09 and 2022-05-08:
   ```sql
   SELECT *
   FROM log_in_attempts
   WHERE login_date = '2022-05-09' OR login_date = '2022-05-08';
   ```
3. **Login attempts outside Mexico** — the team determined the activity originated somewhere other than Mexico:
   ```sql
   SELECT *
   FROM log_in_attempts
   WHERE NOT country LIKE 'MEX%';
   ```
   The `%` wildcard fills in the rest of the country's spelling.
4. **Employees in Marketing, East buildings** — for security updates on specific machines:
   ```sql
   SELECT *
   FROM employees
   WHERE department = 'Marketing' AND office LIKE 'East%';
   ```
5. **Employees in Finance or Sales** — same updates for a second population:
   ```sql
   SELECT *
   FROM employees
   WHERE department = 'Finance' OR department = 'Sales';
   ```
6. **All employees not in IT** — a final round of updates for everyone outside the IT department:
   ```sql
   SELECT *
   FROM employees
   WHERE NOT department = 'Information Technology';
   ```

**What I found:** The after-hours query returned **19 records** of failed login attempts after 18:00. As the worksheet summary puts it: "this is definitely a security issue as it could mean potential threat actors are trying to access the company's system." From there the investigation narrowed to the machines of the employees most at risk, and the team decided to perform security updates on those machines.
**What I'd do in a real SOC:** Use the same filter pattern to scope an investigation fast — time window first, then geography, then the affected population — and save each query so the hunt is reproducible and the next analyst can re-run it. In a real SOC I would also check whether the 19 after-hours failures cluster on one account, one source IP, or one time band before escalating.

## Notes

- The worksheet's own reasoning for each query is preserved above (why `AND` vs `OR`, what `NOT` and `LIKE '%'` do). No query results beyond the 19 after-hours records are stated in the worksheet, so none are claimed here.
