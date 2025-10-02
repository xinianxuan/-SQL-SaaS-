
-- This script sets up Role-Based Access Control (RBAC) for the sql_practise database.
-- It creates two roles: 'sales_role' and 'manager_role' with different permissions.

-- Note: This script uses 'IF NOT EXISTS' which is available in MySQL 8.0+.
-- If you are on an older version, you may need to remove 'IF NOT EXISTS'.

-- Step 1: Create the roles
CREATE ROLE IF NOT EXISTS 'sales_role', 'manager_role';

-- Step 2: Grant permissions to the roles
-- The 'sales_role' can only view (SELECT) and add (INSERT) data.
GRANT SELECT, INSERT ON sql_practise.* TO 'sales_role';

-- The 'manager_role' has full permissions on the database.
GRANT ALL PRIVILEGES ON sql_practise.* TO 'manager_role';

-- Step 3: Create example users
-- IMPORTANT: Replace 'sales_password' and 'manager_password' with strong, secure passwords.
CREATE USER IF NOT EXISTS 'sales_user'@'localhost' IDENTIFIED BY 'sales_password';
CREATE USER IF NOT EXISTS 'manager_user'@'localhost' IDENTIFIED BY 'manager_password';

-- Step 4: Assign the roles to the users
GRANT 'sales_role' TO 'sales_user'@'localhost';
GRANT 'manager_role' TO 'manager_user'@'localhost';

-- Step 5: Set the default roles for the users
-- This ensures the role is active when the user logs in.
SET DEFAULT ROLE 'sales_role' TO 'sales_user'@'localhost';
SET DEFAULT ROLE 'manager_role' TO 'manager_user'@'localhost';

FLUSH PRIVILEGES;

SELECT 'Roles and users created successfully.' AS status;

-- How to verify:
-- 1. Log in as 'sales_user': mysql -u sales_user -p
-- 2. Try to delete data: DELETE FROM sql_practise.fact_subscriptions LIMIT 1; -- This should fail.
-- 3. Try to insert data: -- This should succeed (assuming you provide valid data).

-- 1. Log in as 'manager_user': mysql -u manager_user -p
-- 2. Try to delete data: DELETE FROM sql_practise.fact_subscriptions LIMIT 1; -- This should succeed.
