create database Kolar_Fresh;
use Kolar_Fresh;

CREATE TABLE raw_kfa_trades (
    TXN_NO VARCHAR(255),
    TXN_DATE VARCHAR(255),
    TYPE VARCHAR(255),
    PARTY_CODE VARCHAR(255),
    PARTY_NAME VARCHAR(255),
    MOBILE VARCHAR(255),
    VILLAGE VARCHAR(255),
    VARIETY VARCHAR(255),
    GRADE VARCHAR(255),
    QTY VARCHAR(255),
    UNIT VARCHAR(255),
    RATE VARCHAR(255),
    AMOUNT VARCHAR(255),
    MARKET VARCHAR(255),
    PAY_DATE VARCHAR(255),
    REMARKS VARCHAR(255),
    REJECT_PCT VARCHAR(255),
    TRUCK_NO VARCHAR(255)
);


show tables;

-- DECEMBER

select 
      count(*) as total_rows
from raw_kfa_trades;


select * from
raw_kfa_trades
limit 10;


-- JANUARY

select 
     count(*) as total_rows
from raw_kfa_trades;

select * from 
raw_kfa_trades
limit 10;


-- FEBRUARY

select 
     count(*) as total_rows
from raw_kfa_trades;

select * from
raw_kfa_trades
limit 10;


-- MARCH

select 
    count(*) as total_rows
from raw_kfa_trades;

select * from
raw_kfa_trades
limit 10;



-- APRIL

select 
     count(*) as total_rows
from raw_kfa_trades;

select * from
raw_kfa_trades
limit 10;


-- MAY


select 
    count(*) as total_rows
from raw_kfa_trades;

select * from 
raw_kfa_trades
limit 10;


-- JUNE


select 
    count(*) as total_rows
from raw_kfa_trades;

select * from 
raw_kfa_trades
limit 10;


-- JULY


select 
    count(*) as total_rows
from raw_kfa_trades;

select * from
raw_kfa_trades
limit 10;


-- AUGUST

select
    count(*) as total_rows
from raw_kfa_trades;

select * from 
raw_kfa_trades
limit 10;


-- SEPTEMBER

select 
    count(*) as total_rows
from raw_kfa_trades;

select * from 
raw_kfa_trades
limit 10;


-- OCTOBER

select 
     count(*) as total_rows
from raw_kfa_trades;


select * from
raw_kfa_trades
limit 10;


-- NOVEMBER


select 
    count(*) as total_rows
from raw_kfa_trades;

select * from 
raw_kfa_trades
limit 10;
