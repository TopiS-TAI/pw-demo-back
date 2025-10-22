CREATE TABLE todos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(255),
    description TEXT,
    due DATE DEFAULT Null,
    checked BOOLEAN DEFAULT 0
    );

INSERT INTO todos (title, description, due) VALUES('Do it','Lets gooo','2020-01-01'), ('Or do not','Oh snap','2020-02-02'), ('There is no try','Yes master','2020-03-03');
