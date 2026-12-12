-- The scary ones, newest first
SELECT name, favorite_color
FROM monsters
WHERE is_scary = 1
ORDER BY created_at DESC
LIMIT 10;
