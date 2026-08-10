create database restaurant_db;
use restaurant_db;

create table categories(
	id int primary key auto_increment,
    name varchar(50) unique not null
);

CREATE TABLE dishes(
	id int primary key auto_increment,
    name varchar(100) unique not null,
    price float not null,
    category_id int,
    foreign key (category_id) references categories.category_id 
);