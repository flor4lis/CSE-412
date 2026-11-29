--For game table
ALTER table game add Primary key (app_id);

--For category table
ALTER table category add Primary key (category_id);

--For developer table
ALTER table developer add Primary key (developer_id);

--For genre table
ALTER table genre add Primary key (genre_id);

--For publisher table
ALTER table publisher add Primary key (publisher_id);

--For review table
Alter table review add primary key (review_id);

--For steam_user table
ALTER table steam_user add Primary key (steamid);

--For tag table
ALTER table tag add Primary key (tag_id);

--For game_category table
ALTER table game_category add Primary key (app_id, category_id);

--For game_developer table
ALTER table game_developer add Primary key (app_id, developer_id);


--For game_genre table
ALTER table game_genre add Primary key (app_id, genre_id);
Commit work;

--For game_publisher table
ALTER table game_publisher add Primary key (app_id, publisher_id);

--For game_tag table
ALTER table game_tag add Primary key (app_id, tag_id);

Commit work;

--Foregin keys



--For game_category table
ALTER table game_category add Foreign key (app_id) references game;
ALTER table game_category add Foreign key (category_id) references category;

--For game_developer table
ALTER table game_developer add Foreign key (app_id) references game;
ALTER table game_developer add Foreign key (developer_id) references developer;


--For game_genre table
ALTER table game_genre add Foreign key (app_id) references game;
ALTER table game_genre add Foreign key (genre_id) references genre;


--For game_publisher table
ALTER table game_publisher add Foreign key (app_id) references game;
ALTER table game_publisher add Foreign key (publisher_id) references publisher;


--For game_tag table
ALTER table game_tag add Foreign key (app_id) references game;
ALTER table game_tag add Foreign key (tag_id) references tag;

commit work;

Alter table review add Foreign key (app_id) references game;
Alter table review add Foreign key (steamid) references steam_user;

commit work;
