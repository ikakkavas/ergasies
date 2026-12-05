SELECT
    n.neighbourhood,
    COUNT(f.listing_id) AS total_listings,
    ROUND(AVG(f.price), 2) AS average_price,
    MIN(f.price) AS minimum_price,
    MAX(f.price) AS maximum_price
FROM fact_listings f
JOIN dim_neighbourhoods n
    ON f.neighbourhood_id = n.neighbourhood_id
WHERE f.price IS NOT NULL
GROUP BY n.neighbourhood
HAVING COUNT(f.listing_id) >= 10
ORDER BY average_price DESC;


SELECT
    r.room_type,
    COUNT(f.listing_id) AS total_listings,
    ROUND(AVG(f.price), 2) AS average_price,
    ROUND(AVG(f.number_of_reviews), 2) AS average_reviews,
    ROUND(AVG(f.availability_365), 2) AS average_availability
FROM fact_listings f
JOIN dim_room_types r
    ON f.room_type_id = r.room_type_id
GROUP BY r.room_type
ORDER BY total_listings DESC;


SELECT
    h.host_id,
    h.host_name,
    COUNT(f.listing_id) AS total_listings,
    ROUND(AVG(f.price), 2) AS average_price,
    SUM(f.number_of_reviews) AS total_reviews,
    ROUND(AVG(f.availability_365), 2) AS average_availability
FROM dim_hosts h
JOIN fact_listings f
    ON h.host_id = f.host_id
GROUP BY
    h.host_id,
    h.host_name
HAVING COUNT(f.listing_id) >= 2
ORDER BY total_listings DESC
LIMIT 20;
