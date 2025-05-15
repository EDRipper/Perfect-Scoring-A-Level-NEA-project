from flask import Flask
from flask_sqlalchemy import SQLAlchemy #used to connect to a SQL database

app = Flask(__name__)#create a flask app

#configure SQLalchemy to connect to my database
SQLALCHEMY_DATABASE_URI = "mysql+mysqlconnector://{username}:{password}@{hostname}/{databasename}".format(
    username="euanRipper",
    password="",#removed (original DB credential scrubbed for public showcase)
    hostname="euanRipper.mysql.pythonanywhere-services.com",
    databasename='euanRipper$default',
)
app.config["SQLALCHEMY_DATABASE_URI"] = SQLALCHEMY_DATABASE_URI#set address of our server to string defined above
app.config["SQLALCHEMY_POOL_RECYCLE"] = 299#delete unnused connections after 299s to avoid lag
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False #avoid unnescecary storage

db = SQLAlchemy(app)#allow us to refer to the database as db

class result(db.Model):
    #the model sets out our table layout
    __tablename__ = "leaderboard"
    email=db.Column(db.String(100),primary_key=False, nullable=False, unique=False)
    moves = db.Column(db.Integer, primary_key=False,nullable=False,unique=False)#moves is how many moves they took
    username = db.Column(db.String(100),primary_key=False, nullable=True, unique=False)#string of max 100 chr
    UID = db.Column(db.Integer, unique=False,primary_key=True, nullable=True)#string of max 120 chr
    def __init__(self, username="",moves=999, UID="0",email=""):#initialize
        self.username = username
        self.UID = UID
        self.email=email
        self.moves=moves

class streaks(db.Model):
    #the model sets out our table layout
    __tablename__ = "streaks"

    email=db.Column(db.String(100),primary_key=True, nullable=False, unique=True)
    streak = db.Column(db.Integer, primary_key=False,nullable=False,unique=False)
    #moves is how many moves they took

    def __init__(self,streak=999,email=""):#initialize
        self.email=email
        self.streak=streak

    def __repr__(self):#represent function allows object to be read as a list
        return f'<result {self.email!r}>'

streakList=[]#gather the days streaks
streakQuery=streaks.query.all()
for item in streakQuery:
    streakList.append([item.email,item.streak])

entriesList=[]#gather all the days entries
entriesQuery=result.query.all()
for item in entriesQuery:
    entriesList.append([item.email])

keep=[]
for item in streakList:
    if item in entriesList:#only keep streaks that were maintained
        keep.append(item)

db.session.query(result).delete()
db.session.query(streaks).delete()#wipe the leaderboards.

for item in keep:
    streakInfo=result(email=item[0],streak=int(item[1]))
    db.session.add(streakInfo)#add back into database

db.session.commit()#update changes

minimumMovesList=[]

conditions=[
[['-', 3], ['-', 12], ['/', 6], ['-', 4]],
[['/', 6], ['+', 5], ['*', 9]],
[['-', 3], ['*', 7], ['*', 10]],
[['-', 12], ['+', 10], ['+', 7], ['/', 4]],
[['*', 7], ['-', 4], ['+', 3]],
[['+', 11], ['/', 5], ['-', 7], ['-', 9]],
[['*', 7], ['/', 6], ['*', 9], ['+', 5]],
[['/', 7], ['/', 3], ['+', 4]]
]

solutions=[
['7', '8', ' ', '6', '3', '2', '1', '5', '4'],
[' ', '6', '1', '8', '2', '4', '7', '3', '5'],
['7', ' ', '8', '6', '3', '2', '1', '5', '4'],
[' ', '8', '6', '7', '2', '5', '3', '4', '1'],
['1', '8', '4', '6', '3', '2', '7', '5', ' '],
[' ', '6', '8', '5', '7', '2', '3', '1', '4'],
[' ', '6', '1', '8', '2', '4', '7', '3', '5'],
['8', '1', ' ', '2', '6', '3', '4', '7', '5']
]

f = open("/home/euanRipper/mysite/static/counter.txt", "r")
ticker=f.read()
ticker=(int(ticker)+1)%8
f.close()

f = open("/home/euanRipper/mysite/static/counter.txt", "w")
f.write(str(ticker))
f.close()

f = open("/home/euanRipper/mysite/static/condition.txt", "w")
f.write(str(conditions[ticker]))
f.close()

f = open("/home/euanRipper/mysite/static/solution.txt", "w")
f.write(str(solutions[ticker]))
f.close()

ideals=["51","48","56","45","50","59","54","51"]#minimum moves to solve each puzzle

f = open("/home/euanRipper/mysite/static/ideal.txt", "w")
f.write(str(ideals[ticker]))
f.close()





