# Write your MySQL query statement below
SELECT 
    s.user_id,                                             -- Select every user's ID
    ROUND(                                                 -- Round the final rate to 2 decimal places
        AVG(IF(c.action = 'confirmed', 1, 0)),             -- 1 if 'confirmed', 0 if 'timeout' or NULL; AVG = confirmed / total
        2
    ) AS confirmation_rate                                 -- Name the output column as required
FROM Signups s                                             -- Start from Signups so no user is dropped
LEFT JOIN Confirmations c                                  -- Keep users with 0 confirmation requests
    ON s.user_id = c.user_id                               -- Match on user_id (time_stamp is not needed)
GROUP BY s.user_id;                                        -- Aggregate the rate per user