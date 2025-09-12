use luxuryhousingsales;
Select * from house_price_prediction;
drop table house_price_prediction;
ALTER TABLE house_price_prediction DROP COLUMN AVG_TRAFFIC_TIME_MIN;
ALTER TABLE house_price_prediction DROP COLUMN PURCHASE_QUARTER;
select *,(((TICKET_PRICE_CR)*10000000/UNIT_SIZE_SQFT)) AS PRICE_PER_SQFT FROM house_price_prediction;
select BOOKING_STATUS,count(BOOKING_STATUS) as Booking_count ,MICRO_MARKET, QUARTER from house_price_prediction group by  BOOKING_STATUS,MICRO_MARKET,QUARTER order by QUARTER  ;
SELECT DEVELOPER_NAME,SUM(TICKET_PRICE_CR) AS TOTAL_TICKET_SALES ,AVG(TICKET_PRICE_CR) AS AVG_TICKET_SIZE FROM house_price_prediction GROUP BY DEVELOPER_NAME ORDER BY TOTAL_TICKET_SALES DESC;
SELECT AMENITY_SCORE,DEVELOPER_NAME,count(Property_ID) as Project_count,
    (SUM(CASE WHEN BOOKING_STATUS = 'Booked' THEN 1 ELSE 0 END) * 1.0 
     / COUNT(*)) * 100 AS booking_success_rate
FROM house_price_prediction group by AMENITY_SCORE ,DEVELOPER_NAME;
select MICRO_MARKET,DEVELOPER_NAME (SUM(CASE WHEN BOOKING_STATUS = 'Booked' THEN 1 ELSE 0 END) * 1.0 
     / COUNT(*)) * 100 AS booking_success_rate;
SELECT 
    BOOKING_STATUS,MICRO_MARKET,
    COUNT(*) AS total_bookings,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS percentage
FROM house_price_prediction
GROUP BY BOOKING_STATUS,MICRO_MARKET;
SELECT 
    POSSESSION_STATUS,
    COUNT(*) AS total_bookings,
    SUM(CASE WHEN BOOKING_STATUS = 'Booked' THEN 1 ELSE 0 END) AS booked_count,
    ROUND(
        (SUM(CASE WHEN BOOKING_STATUS = 'Booked' THEN 1.0 ELSE 0 END) / COUNT(*)) * 100, 2
    ) AS booking_success_rate
FROM house_price_prediction
GROUP BY POSSESSION_STATUS;
SELECT
    amenity_score,DEVELOPER_NAME,
    COUNT(*) AS project_count,
    SUM(CASE WHEN booking_status = 'Booked' THEN 1 ELSE 0 END) * 1.0 / COUNT(*) * 100 AS booking_conversion_rate
FROM house_price_prediction
GROUP BY amenity_score,DEVELOPER_NAME
ORDER BY amenity_score;
select MICRO_MARKET, 
CONFIGURATION, SUM(CASE WHEN BOOKING_STATUS = 'Booked' THEN 1 ELSE 0 END) AS Booking_count from house_price_prediction group by CONFIGURATION,MICRO_MARKET;
select MICRO_MARKET,SALES_CHANNEL,CONNECTIVITY_SCORE,
SUM(CASE WHEN BOOKING_STATUS = 'Booked' THEN 1 ELSE 0 END) AS Booking_count from house_price_prediction   group by MICRO_MARKET ,SALES_CHANNEL,CONNECTIVITY_SCORE  order by CONNECTIVITY_SCORE desc;
select DEVELOPER_NAME as Builder,sum(TICKET_PRICE_CR)as Total_sales,QUARTER,YEAR from house_price_prediction group by Builder,YEAR,QUARTER;
select BUYER_TYPE,POSSESSION_STATUS,BOOKING_STATUS,NRI_BUYER,LOCALITY_INFRA_SCORE from house_price_prediction;
select MICRO_MARKET,DEVELOPER_NAME,POSSESSION_STATUS from house_price_prediction;
SELECT 
    DEVELOPER_NAME,
    SUM(CASE WHEN BOOKING_STATUS = 'Booked' THEN TICKET_PRICE_CR ELSE 0 END) AS total_revenue_cr,
    COUNT(*) AS total_units,
     SUM(CASE WHEN BOOKING_STATUS = 'Booked' THEN 1 ELSE 0 END) AS booked_units
    
FROM house_price_prediction
GROUP BY DEVELOPER_NAME
ORDER BY total_revenue_cr DESC
LIMIT 5;
