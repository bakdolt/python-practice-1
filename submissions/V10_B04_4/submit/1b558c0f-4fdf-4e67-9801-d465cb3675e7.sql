SELECT d.id AS document_id
FROM documents AS d
WHERE NOT EXISTS (
    SELECT 1 FROM users AS u WHERE u.id = d.user_id
)
ORDER BY d.id