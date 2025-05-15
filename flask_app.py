###imports###
from flask import Flask, render_template, request, session, jsonify #used to send data to page
import random #used to shuffle arrays
import time#used for generating a random number seed
import ast #used for safely evaluating strings into python objects
import json#used for passing data

def sort(inputList):
    if len(inputList)<2:
        return inputList
    extra=False
    from math import floor#round down function
    from math import log#log function to calculate how many splits to make on a list based

    #make list of even length, store any extra item
    if len(inputList)%2 != 0:
        extra=inputList[-1]
        inputList.pop(-1)


    #function to split a list and return either half of it as a new list
    def Split(inputList,output):
        if output == 0:
            return inputList[0:floor(len(inputList)/2)]
        if output == 1:
            return inputList[floor(len(inputList)/2):len(inputList)]

    def SplitAndSelect(depth,item,inputList):#grab value from tree with depth and position
       item = (str(bin(item)))[2:len(str(bin(item)))] #convert to binary
       while len(item)<depth:
           item="0"+item
       for selector in range(depth):
           inputList=Split(inputList,int(item[selector]))
       return inputList

    layers=[]

    #divide up the original list, storing each chain in a tree, for example:
    #
    #         [3, 5, 7, 2]
    #           /      \
    #       [3, 5]    [7, 2]
    #       /   \     /    \
    #      [3] [5]   [7]  [2]
    #
    #is stored as:
    #[[3, 5, 7, 2],[[3,5],[7,2]],[[3],[5],[7],[2]]]
    #
    #generate tree, divide
    for depth in range(1,int(log(len(inputList),2))+2):
        layer=[]
        print("splitting everything in layer "+str(depth))
        for item in range(2**depth):
            layer.append(SplitAndSelect(depth,item,inputList))
        print(layer)
        layers.append(layer)

    print("now applying merge sort from bottom up")
    def mergeSort(listA,listB): #take two sorted lists and combine into new sorted list
        pointerA=0
        pointerB=0
        mergedList=[]
        for item in range(len(listA)+len(listB)):
            if pointerA<len(listA) and pointerB<len(listB):#if pointers point to valid places
                if listA[pointerA][1]<listB[pointerB][1] or listA[pointerA][1]==listB[pointerB][1]:#compare
                    mergedList.append(listA[pointerA])#select smaller item, increment pointer
                    pointerA+=1
                else:
                    mergedList.append(listB[pointerB])
                    pointerB+=1

            elif pointerA==len(listA):#if list A is empty
                for item in range(pointerB,len(listB)): #add everything left in listB
                    mergedList.append(listB[item])
                break
            elif pointerB==len(listB): #if list B is empty
                for item in range(pointerA,len(listA)): #add everything left in listA
                    mergedList.append(listA[item])
                break
        return mergedList #return the merged and sorted list

    for counter in range(1,int(log(len(inputList),2))+2):# go through tree and merge sort
        layer=len(layers)-counter#this time start at the bottom of the tree and recombine
        if layer>-1:
            print(layers[layer])
            for item in range(0,int(2**(layer))):
                print("merging "+str(layers[layer][item*2])+" and "+ str(layers[layer][(item*2)+1]))
                layers[layer-1][item]=mergeSort(layers[layer][item*2],layers[layer][(item*2)+1])

    ordered=mergeSort(layers[0][0],layers[0][1])


    if extra!=False:
        print("The original list had an odd number of items Since merge sort works on even sized lists, we add this in at the end")
        for i in range(len(ordered)):
            if extra[1]<ordered[i][1]:
                ordered.insert(i,extra)
                break
        if extra[1]>ordered[-1][1]:
            ordered.append(extra)

    return ordered


def sendEmail(email_reciever,moves,password):
    from email.message import EmailMessage
    import ssl #for security
    import smtplib #for sending emails

    email_sender = 'euanpython@gmail.com' #sender
    email_password = ""#removed :)

    subject='Slide Game: your OTP'
    body="Congratulations on winning the game in " + str(moves) + " moves! \n" + "your OTP is: " + str(password)
    em = EmailMessage()
    em['From'] = email_sender
    em['To']=email_reciever
    em['Subject']=subject
    em.set_content(body)

    context = ssl.create_default_context()

    with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp:
        smtp.login(email_sender, email_password)
        smtp.sendmail(email_sender,email_reciever, em.as_string())


def digest(value, key):
    #sum ordinals of the value
    #shift characters of key by this sum
    #convert both key and value to ordinals
    #truncate the longer of key and value
    #find the difference between each number in each string
    #this is the digest
    total=0
    for x in key:
        total+=ord(x)#sum ordinals or key
    total=total%len(value)#calculated shift
    valueAsList=[]
    transformedValue=""
    for x in range(len(value)):
        valueAsList.append(str(value[(x+total)%len(value)]))#apply shift
        valueAsList[-1]=ord(valueAsList[-1])#convert to ordinal
        transformedValue+=str(valueAsList[-1])#concat into string
    keyAsList=[]
    transformedKey=""
    for x in key:
        keyAsList.append(ord(x))#convert key to ord
        transformedKey+=str(ord(x))#concat into string
    digest=""
    for x in range(min(len(transformedKey), len(transformedValue))):#truncate
        digest+=str(abs(int(transformedKey[x])-int(transformedValue[x])))
    return str(digest)


def testConditionsOnState(conditions,state):#test a set of conditions against a given state
    failed=False#assume it passes
    for i in conditions:
        if i[1]in [1,6,11]:#evaluate horizontal equations in form a+b=c
            if eval(state[i[1]-(1+2*i[1]//5)]+i[0]+state[i[1]-(2*i[1]//5)]+"=="+state[i[1]+1-(2*i[1]//5)])==False:
                failed=True
        elif i[1] in [2,7,12]:#evaluate horizontal equations in form a=b+c
            if eval(state[i[1]-(2+2*i[1]//5)]+"=="+state[i[1]-(1+2*i[1]//5)]+i[0]+state[i[1]-(2*i[1]//5)])==False:
                failed=True
        elif i[1] in [3,4,5]:#evaluate vertical equations in form a+b=c
            if eval(state[i[1]-3]+i[0]+state[i[1]]+"=="+state[i[1]+3])==False:
                failed=True
        elif i[1] in [8,9,10]:#evaluate vertical equations in form a=b+c
            if eval(state[i[1]-8]+"=="+state[i[1]-5]+i[0]+state[i[1]-2])==False:
                failed=True
    if failed==False:#if all conditions were met, test passes
        return True
    else:
        return False#otherwise test fails


app = Flask(__name__)#create a flask app
from flask_sqlalchemy import SQLAlchemy #used to connect to a SQL database
import os  # rehosting (showcase): read secrets/config from the environment
app.secret_key = os.environ.get('SECRET_KEY', 'showcase-not-the-original-secret')

#configure SQLalchemy to connect to my database
# original assessed deployment used MySQL on pythonanywhere (password stripped from source).
# rehosting for showcase: default to a local sqlite store so the pages work without the original DB.
SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:////tmp/showcase.db')
app.config["SQLALCHEMY_DATABASE_URI"] = SQLALCHEMY_DATABASE_URI#set address of our server to string defined above
app.config["SQLALCHEMY_POOL_RECYCLE"] = 299#delete unnused connections after 299s to avoid lag
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False #avoid unnescecary storage

db = SQLAlchemy(app)#allow us to refer to the database as db

class streaks(db.Model):
    #the model sets out our table layout
    __tablename__ = "streaks"

    email=db.Column(db.String(100),primary_key=True, nullable=False, unique=True)
    streak = db.Column(db.Integer, primary_key=False,nullable=False,unique=False)#moves is how many moves they took

    def __init__(self,streak=999,email=""):#initialize
        self.email=email
        self.streak=streak

    def __repr__(self):#represent function allows object to be read as a list
        return f'<result {self.email!r}>'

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

    def __repr__(self):#represent function allows object to be read as a list
        return f'<result {self.username!r}>'

@app.route('/about', methods = ['POST','GET'])#data is sent here
def about():
    return render_template('about.html')

@app.route('/',methods=['GET', 'POST'])#the landing page for the website
def index():
    session['currentID']={'ID':random.randint(0,2000000000)}
    return render_template('welcome.html')#render the template with this order.

@app.route('/<path:path>')
def map(path):#static file server
    #<path:path> means store an arbitrary path in the path variable
    #fetch and serve a static file upon request
    #map static file to path wrapped and wrap in template
    #I can fetch the file this way because templates are a special case
    #so I can unwrap the template later and extract only the body of text
    if path == "HardSolus.txt":
        #for security, only map accross the file I want to serve
        return render_template('HardSolus.txt')
    if path == "sitemap.xml":
        return render_template('sitemap.xml')
    else:
        return "<h1>404!</h1> How did you get here? -email me if you have found a bug: euanpython@gmail.com"

@app.route('/postPSWD', methods = ['POST','GET'])#data is sent here
def postPSWD():
    data = session.get('field')
    user = data.get('user')
    Tx=300 #password is valid for 5 minutes or 300 seconds
    T=time.time() #Time at password checking
    idfield=session.get('currentID')
    T=int(T)+idfield.get('ID')
    total = 0
    for x in user:
        total+=ord(x)#sum ordinals of username
    T+=total
    Ct=int((T)/Tx) #how many batches of Tx seconds since EPOC
    key="\12zA 67XQLB/"#do not include in NEA
    recievedPassword = request.form['password']
    passwordGenerated=digest(key,str(Ct+int(((T)/Tx)-Ct)))
    try:
        if int(passwordGenerated)==int(recievedPassword):
            passwordGenerated=""#wipe password for securityS
            data = session.get('field')
            moves = data.get('moves')
            email= data.get('user')
            username=email[0:5]
            entriesQuery=result.query.all()#gather the days entries
            repeat=False
            for item in entriesQuery:#check if current item already entered
                if str(item.email) == str(email):
                    repeat=True#record as a boolean
            if repeat == False:#if player playing for the first time this day
                streakQuery=streaks.query.all()
                existing=False
                for item in streakQuery:
                    if str(item.email) == str(email):
                        existing = True#record if they already have a streak
                        currentStreak=item.streak
                        session['streak']={'streak': int(currentStreak)}
                        break

            if repeat == False and existing == False:#if this is someone without a streak playing for the first time today
                streakToAdd=streaks(email=email,streak=1)#give them a streak of 1
                db.session.add(streakToAdd)
                session['streak']={'streak': int(1)}
            elif repeat == False and existing == True:#else increment the existing streak
                streak = streaks.query.filter_by(email=email).first()
                streak.streak += 1
                session['streak']={'streak': streak.streak}
                #update streak, this is committed later

            yourScore=result(email=email,moves=int(moves),username=str(username),UID=int(moves)+random.randint(0,100))
            db.session.add(yourScore)#add score to DB scoreboard
            db.session.commit()#close session
            return jsonify({'success': True, 'message': 'Authentication successful'})
        else:
            passwordGenerated=""#wipe password for security
            return jsonify({'success': False, 'message': 'password does not match'})
    except:
        return jsonify({'success': False, 'message': 'password not a valid string'})

@app.route('/post', methods = ['POST','GET'])#data is sent here
def post():
    user = request.form.get('user')
    moves = request.form.get('moves')
    Tx=300 #password is valid for 5 minutes or 300 seconds
    T=time.time() #Time at password checking
    idfield=session.get('currentID')
    T=int(T)+idfield.get('ID')
    total = 0
    for x in user:
        total+=ord(x)#sum ordinals of username
    T+=total
    Ct=int((T)/Tx) #how many batches of Tx seconds since EPOC
    key="\12zA 67XQLB/"#do not include in NEA
    #TOTP value(K) = HOTP value(K, Ct)
    passwordGenerated=digest(key,str(Ct+int(((T)/Tx)-Ct)))
    try:#attempt to send an email, fails if email address was fake
        sendEmail(user,moves,passwordGenerated)
        session['field'] = {'user': user, 'moves': moves}
        passwordGenerated=""#wipe password for security
        return jsonify({'success': True, 'message': 'Valid Email'})
    except:#email was not valid
        passwordGenerated=""#wipe password for security
        return jsonify({'success': False, 'message': 'invalid Email'})


@app.route('/review', methods = ['GET','POST'])
def review():
    #review.jsdata = request.form['CollectedPSWD']#take password sent by the form
    leaderboard=[]
    results=result.query.all()
    for item in results:
        leaderboard.append([item.username,item.moves])
    leaderboard=sort(leaderboard)
    leaderboard=leaderboard[0:5]
    data = session.get('field')
    moves = data.get('moves')
    email = data.get('user')
    data = session.get('streak')
    streak = 1
    #data.get('streak')
    string = "You: " + str(email[0:5]) + ", "+str(moves) + " moves"
    f = open("static/ideal.txt", "r")
    optimal = f.read()
    f.close()
    string += "<br>Optimal: " + optimal
    for i in range(len(leaderboard)):
        string += "<br>"+str(i+1)+") " + str(leaderboard[i][0])+": " + str(leaderboard[i][1])
    return render_template('results.html', string = string, streak=str(streak))


@app.route('/hard',methods=['GET', 'POST'])
def load():
    conditions=[['+',1], ['+',4]]
    order=["1","2","3","4","5","6","7","8"]#create an array of all tiles
    def shuffleFunc(order):#pass the unshuffled array into a shuffling function
        inversions=0
        random.shuffle(order)#randomly jumble the original array
        for i in range(len(order)):
            for j in range(len(order)):
                if j>i and int(order[j])<int(order[i]):
                    inversions+=1#count every inversion
        if inversions%2==0:
            shuffleFunc(order)#if the result is unsolvable, recursively call the shuffle again
        else:
            order.insert(random.randint(0,8)," ")#if the result is solvable, randomly insert the blank space
        return order#exit, returning the solvable array.
    order = shuffleFunc(order)#call for a shuffle on the order
    conditions=[['+',1], ['+',4]]
    with open('static/HardSolutions.txt') as solutions:
        solus=ast.literal_eval(solutions.read())
    return render_template('index.html',current=order,start=True,UID=0,Conditions=conditions,solutions=solus)#send this array to the webpage to be rendered

@app.route('/demon', methods=['GET', 'POST'])
def demon():
    f = open("static/condition.txt", "r")
    conditions=f.read()
    f.close()
    conditions=ast.literal_eval(conditions)
    f = open("static/solution.txt", "r")
    solution=f.read()
    f.close()
    solution=ast.literal_eval(solution)
    order=['5', '8', ' ', '1', '7', '6', '4', '2', '3']
    return render_template('index.html',current=order,start=True,UID=0,Conditions=conditions,solutions=solution)#send this array to the webpage to be rendered


@app.route('/easy',methods=['GET', 'POST'])#this is the link the randomize button leads to
def randomized():#when the user comes to this link, run this function.
    conditions=[]
    order=["1","2","3","4","5","6","7","8"]#create an array of all tiles
    def shuffleFunc(order):#pass the unshuffled array into a shuffling function
        inversions=0
        random.shuffle(order)#randomly jumble the original array
        for i in range(len(order)):
            for j in range(len(order)):
                if j>i and int(order[j])<int(order[i]):
                    inversions+=1#count every inversion
        if inversions%2==1:
            shuffleFunc(order)#if the result is unsolvable, recursively call the shuffle again
        else:
            order.insert(random.randint(0,8)," ")#if the result is solvable, randomly insert the blank space
        return order#exit, returning the solvable array.
    order = shuffleFunc(order)#call for a shuffle on the order
    return render_template('index.html',current=order,start=True,UID=0,Conditions=conditions,solutions=["1","2","3","4","5","6","7","8"," "])#send this array to the webpage to be rendered


# rehosting (showcase): create the leaderboard/streak tables on the showcase DB if they do not exist.
# wrapped so a read-only or unreachable store cannot stop the puzzle itself from serving.
try:
    with app.app_context():
        db.create_all()
except Exception:
    pass

