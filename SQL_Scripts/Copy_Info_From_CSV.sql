copy category from 'C:..\pgAdmin 4\runtime\data\category.csv'
with delimiter ',' CSV header;

copy developer from '..\pgAdmin 4\runtime\data\developer.csv'
with delimiter ',' CSV header;

copy game from '..\pgAdmin 4\runtime\data\game.csv'
with delimiter ',' CSV header;

copy genre from '..\pgAdmin 4\runtime\data\genre.csv'
with delimiter ',' CSV header;

copy publisher from '..\pgAdmin 4\runtime\data\publisher.csv'
with delimiter ',' CSV header;

copy review from '..\pgAdmin 4\runtime\data\review.csv'
with delimiter ',' CSV header;

copy steam_user from '..\pgAdmin 4\runtime\data\steam_user.csv'
with delimiter ',' CSV header;

copy tag from '..\pgAdmin 4\runtime\data\tag.csv'
with delimiter ',' CSV header;

copy game_category from '..\pgAdmin 4\runtime\data\game_category.csv'
with delimiter ',' CSV header;

copy game_developer from '..\pgAdmin 4\runtime\data\game_developer.csv'
with delimiter ',' CSV header;

copy game_genre from '..\pgAdmin 4\runtime\data\game_genre.csv'
with delimiter ',' CSV header;

copy game_publisher from '..\pgAdmin 4\runtime\data\game_publisher.csv'
with delimiter ',' CSV header;

copy game_tag from '..\\pgAdmin 4\runtime\data\game_tag.csv'
with delimiter ',' CSV header;

--Dropping unneeded columns
Alter table game Drop column ingest_run_id;

Alter table review Drop column ingest_run_id;

Alter table steam_user Drop column ingest_run_id;




