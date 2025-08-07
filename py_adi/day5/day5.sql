-- create table user(
-- id int not null,
-- name varchar(50),
-- primary key (id)
-- )

-- ALTER TABLE user ADD password varchar(50)
select * from user
-- insert into user (id,name,password,phoneno) values (2,"bot2",1122,9898989898),(3,"bot3",1122,9898989898),(4,"bot4",1122,9898989898)
-- ALTER TABLE user ADD email varchar (50)
-- update user set email='test1@gmail.com',password='pass1'where id=2
-- update user set email='test2@gmail.com',password='pass2'where id=3
-- update user set email='test3@gmail.com',password='pass3'where id=4
-- update user set phoneno = "232323" where id=1
-- insert into user (phoneno) values (2092092)
-- select * from user where email = "test@gmail.com" and password="pass"
-- SELECT * FROM user WHERE name LIKE '%1';
-- delete from user where id =4

-- create table hobbies(
-- id int not null,
-- user_id int,
-- hobbies text,
-- primary key (id)
-- )

-- insert into hobbies (id,hobbies) values (2,"dig"),(3,"fly")
-- alter table hobbies add bobies varchar (50) not null 
-- update hobbies set bobies ="baggy" where id=1
-- update hobbies set bobies ="saggy" where id=2
-- update hobbies set bobies ="gaggy" where id=3

-- select * from user as u left join hobbies as h on  h.id=u.id where u.id=2