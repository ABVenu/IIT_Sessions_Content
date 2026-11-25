0:00

Thank you.

0:02

Thank you.

0:32

Hey, good evening everyone. Can everyone please confirm in chat? You are able to hear me.

0:40

Am I audible folks?

0:44

Hey, good evening. How's everyone doing?

0:50

Give me a minute. We will get started in next few minutes.

1:00

Is anyone having any doubt from the previous class, folks?

1:10

Anyone has any doubts from the previous class?

1:30

Just give me a minute.

2:00

Okay, let's get started then.

2:08

Books, anyone has any doubts from the previous class?

2:12

Did you try creating the schema, the database schema that we created of the project?

2:21

Did you try yourself by creating it?

2:27

Let me know.

2:30

Did you try it? Everyone?

2:38

If you haven't, you can drop a no at least. Don't be silent, right?

2:43

What's the point of being silent here?

2:46

Did you try it or not? You can drop yes or no, right?

2:51

At least be open about whether you tried it or not, right?

2:55

Why you have to stay silent? Why you have to lie to yourself?

3:00

Yes, now people are responding. So why I have to tell it? See, again, I'm saying, I told you one very important thing. If you want to improve, you have to be honest with yourself first. Be open and say, no, Tanishk, I did not get a chance to try. Staying silent and, see, at the end, you are not preparing for answering to me. You are preparing for your interviews, right? In an interview, you cannot lie to yourself.

3:30

Right. So we open always. It's okay. But again, after the class, please try it.

3:36

As I said, multiple times, this project is going to be big.

3:40

If you don't practice it, you will not understand anything out of this project.

3:46

Again, I'm saying, without practice, you will not understand anything out of this project.

3:52

Then don't say after the classes, Sanishka, I had not understood this project and all.

3:57

Because you're not practicing. It will not magically come to.

4:00

you, right? You will have to put some hard work, then only you will get it. Otherwise, everyone can get it.

4:05

What's the difference between you and everyone then? Right? The faster you learn this part,

4:12

the faster you will improve. Trust me. You are thinking that I will attend the class. I will

4:17

understand everything. No, it's not going to happen. Trust me. Okay, let's get started. So

4:24

if you see, in the previous class, we started with the complete capstone process.

4:30

where we define the problem statement, where we completed the small HLD part of it, how it will look like, then we understood the database schema, and then we define the goals and non-goals and the core features.

4:43

Today's objectives are, today we will plan, so today also, if you remember, I told you in the previous class itself, today we will plan the APIs that we will be creating complete API documentation, complete API document, complete API document endpoint,

5:00

complete request and response structure, how we will do authentication, that also we will define.

5:06

So today, in the next class, we will start the implementation.

5:10

Before that, we have already defined the schema.

5:13

Today, we are going to define our API structures, API endpoints. Does that make sense?

5:19

So we will brainstorm what all APIs will be there in our backend servers through which data can be there.

5:25

Now, how will we decide what all API should be there based on the requirement again?

5:30

based on whether these are the requirements are being met through my APIs or not, we will define the APIs.

5:35

Does that make sense? Everyone? Are you clear with this? Anyone has any doubts in this one?

5:45

Let me know, folks. Anyone has any doubts?

5:49

Okay. If you see the mental map also, mental map is pretty straightforward for today.

6:02

Today, so as I told you, this project is not going to be a small project like this. It's a big project,

6:08

so we need to break it down into multiple things. In the previous class, we already completed our

6:13

complete database schema of what we're going to store. In today's class, we are trying to complete database schema of what we're going to store.

6:16

In today's class, we are trying to complete our API endpoints, right?

6:22

What other API should be there so that it meets our requirement.

6:26

Then the most important thing, authentication. How will we create authentication so that every API can,

6:33

you can actually figure it out what your normal user is calling or a customer, a restaurant owner is calling,

6:39

or admin is calling, these kind of things today we will understand.

6:42

Does that make sense? Everyone is clear? Let me open the board as well.

6:46

Just give me a minute just give me a minute.

7:16

Okay.

7:23

Are you able to see the board folks?

7:39

Can everyone confirm in chat?

7:46

Drop a yes if you are able to see the board folks.

7:53

Okay.

7:58

So if you remember, this is the board from our previous class that we completely tried, the complete

8:06

database scheme and all of that we did.

8:09

Here itself, we listed down all the requirements and all of that, right?

8:13

We completed this much part in the previous class.

8:16

Now if you see, today what we are doing is, first thing we need to learn today.

8:23

So let's list down what we will have to do by the end of the class.

8:27

We need to list down those.

8:29

Okay.

8:30

Important thing is authentication and authorization that we need to understand.

8:35

Okay, just a minute.

8:46

Okay. First, we will understand authentication and authorization. And these are very important. Trust me, very, very important. In short form, we call authentication as authent and authorization as ortho-g.

9:08

Make sense? Orthen and odd-Z. And today we need to understand what are these and why these and why these are important?

9:16

And these are very, very important. Okay? Let me explain you. So if you remember, when I, when we were discussing the requirements, does everyone remember that we have multiple types of users, everyone? We have different, different types of users, right? We have normal user who will use the app, and then there are restaurant owners, and then there are delivery partners, and then there are admins. Does everyone remember? I would need yes or no from everyone.

9:45

and let's make it a bit interactive, right? This class should not be a dead class, right? This is the project that you are building. So you should be interested in, right? You should be asking questions, interactions should be there in this. Yes. Now, if you remember, there were multiple types of users. And if everyone hits the same API that we will be creating, let's say if you create a slash A API, assume, you have created a slash A API. Now,

10:15

How will you know? So this slash a API can be hit by any type of user. Do you agree? Everyone? So take it. Let me give you an example. Let's say in your backend server, you have created a slash. This is a get API slash, let's say, sales. It gives you sales data. Okay? It's a get API and it gives you sales data.

10:45

Now, this is an API in my backend server. In using fast API, we will create this API.

10:51

Everyone agrees. Using fast API, we will create this API simple app.get slash sales. And whenever it comes, we will write the logic.

10:59

Whatever logic we will have to write. Correct. Now understand one important thing.

11:06

This slash sales API is open to everyone. That means anyone can hit this API, isn't it?

11:14

tell me, folks. Everyone can hit this API. But now the question comes in. Do I want to give sales data to everyone?

11:28

Should that happen? Should I give sales data to every user like this? No, right? I should not be doing it.

11:36

And another example again, think about it. When you take an example of, let's say, a principal, of a college,

11:44

right? In a college, a class teacher cannot remove any student from the college.

11:50

But the college owner can remove any student from the college. Do you agree with me?

11:55

A normal class teacher will not be able to remove a student from the college itself.

12:01

That will be done by a college owner, right? Whoever is the dean or something.

12:06

So the API will be there in the backend server, something like delete API.

12:14

slash student. And in the payload, you will give student ID and all of that, right?

12:20

Let's say student ID, which you want to remove.

12:25

This is the student idea and the reason. You can give the reason. So Dean will give the reason and this reason will be there.

12:31

But now understand one important thing in this. This delete API, which can delete a student.

12:39

Now anyone can hit this API because this is present on internet. Do you agree with me?

12:44

Folks, do you agree with me on this part?

12:47

This API, as soon as I put my backend server on internet, anyone can hit this API?

12:56

But do I want that, that anyone can delete a student from the college, whoever can hit this API?

13:03

Are you getting my part?

13:04

First of all, is the problem statement clear to everyone?

13:11

me know, folks. Is this part clear to everyone? Anyone has any doubts in the problem

13:17

statement. The problem statement makes sense to everyone. I would need yes or no from everyone.

13:23

You can take any example, right? Think about an example of bank. In bank, the employee which are

13:32

working, like the cashier employees and all of that, they have very limited set of operation

13:39

that they can do. Do you agree?

13:41

they cannot just do anything for you they cannot give you a loan without anyone else approval do you agree with me they cannot hit a API slash loan and they cannot give you loan just because they want it the loan will be given only when some senior person gives it right you might have seen this when you take a loan the cashier and all of the people only pitch the loan to you actual approval goes through some senior higher authority person why that is the case

14:11

why the cashier person cannot hit the cashier person can also say I will hit the same API of loan but that will not actually work even if the even if he hits that API

14:23

loan will not be given API will give error similarly your class to let's say this delete student API is there right this delete student API if your class teacher tries to hit this API they can hit there is nothing like that this API will be present on internet do you agree

14:41

As soon as I host my backend server on internet, anyone can hit this API, which is completely fine.

14:48

But the API should give error for the people who are not allowed to hit this API.

14:54

You are getting my part?

14:55

This one?

14:57

That me know, folks. Is this part clear to everyone?

15:00

The API should give error to anyone user who is not allowed to hit this API.

15:07

That means we need to do something which can test.

15:11

us whether it's allowed for this person or it's not allowed for this person. All of

15:16

these things comes in authentication and authorization. Is that part clear? Can I get yes or no from

15:23

everyone, folks? I will spend wait two minutes. If it is not clear, let me know. This is a very

15:31

important concept. It's a big concept. So we will spend good amount of time here. But I don't

15:37

want people asking doubts about this later. So you can ask.

15:41

doubts now. I'm okay to take doubts, any amount of doubts, right now.

16:11

Okay, I think everyone is clear.

16:15

Now let's understand how do we do this?

16:18

So first of all, when I say this, there are two important things.

16:23

There are two terms here.

16:24

One is authentication and one is authorization.

16:28

Right?

16:28

These are two different concepts.

16:31

And what does these mean?

16:32

Let's try to understand that first.

16:36

See, if you see, what is authentication.

16:41

Can anyone take a gap?

16:45

Folks, can anyone take a guess what is authentication?

16:49

What might be authentication?

16:53

Take a guess. I want people to answer.

16:55

Then only we will move forward.

16:57

I don't want a correct answer. I just want answers here.

17:00

Your guesses.

17:02

What do you think

17:05

authentication might be?

17:07

Since we have talked about this a little bit already in the previous class,

17:11

Let me know, folks. What is authentication? What might be authentication? Let's see.

17:22

No. Yeah, someone answered it correctly.

17:35

Authentication and authorization are two very different things.

17:41

Think about it. Take your time and think about it.

17:48

Take your time and think about it.

17:53

But I would need everyone to interact in chat.

18:11

folks take your time and let me know it's a very beautiful concept. And I

18:30

know just brainstorm in your mind a bit so that you remember.

18:41

Yes. Now some people are answering it correctly. Some people's answer is bit correct. No one is perfectly correct right now, which is absolutely fine. Because you are studying it for the first time. I just wanted to understand your thoughts. See, authentication that is AuthN and AuthZ are two different things. And let me explain you what each of does mean.

19:11

Authent, which is Auth-N. Now I will be using short forms.

19:18

Auth-N and Auth-Z. Now let me explain you.

19:24

Authication, through authentication, you get to know, your backend server gets to know who you are.

19:35

Okay. Through authentication,

19:41

Backend server gets to know who you are.

19:57

Basically, if you take an idea.

20:03

Authen means who you are, basically, when you log into, let's say, Netflix.

20:10

they know, right? Tanishk logged in. When you log into some can, your bank application,

20:15

they know Tanishk logged in, right? When you open your computer, your college portal and you log in,

20:21

using your university role number and password, they get to know immediately, okay, Tanishk, this is

20:26

username, Tanishk, username, Tanishk password. So this is Tanishk profile, right? That is authentication.

20:34

Authorization is what you can do.

20:40

Make sense?

20:44

Authorization makes sense that what you can do.

20:48

Let me explain you now.

20:50

Let's say, again, let's go back to college example again, right?

20:56

In a college where you have the same dashboard, college has the same website, right?

21:03

How many of you have used college website?

21:06

College dashports.

21:08

How many of you have used it?

21:10

with your university roll number and password.

21:15

Correct?

21:16

And teachers also use that same website only.

21:19

Have you seen it?

21:21

Teachers also use same website, but they see different data.

21:25

You see different data.

21:27

So now let me explain.

21:30

Teachers also have their ID and password.

21:33

And you have your ID and password.

21:36

When you log in,

21:38

when you log in the web,

21:40

their college back end gets to know, okay, this is Tanishk and this is Mahesh teacher, right?

21:49

They get to know two different things.

21:51

This is Tanishk profile.

21:52

This is Mahesh profile.

21:54

That is coming by authentication.

21:57

The ID and password that you entered, everyone, the ID and the password that you entered,

22:03

using which they figured out who you are, right?

22:07

Basically, which person you are, which ID you.

22:10

you have. It makes sense. That is authentication. But after authentication is successful,

22:16

backend server has figured out, okay, you are Tanishk profile. Using that Tanishk profile,

22:22

backend server will know what Tanishk is allowed to do, how it will know. So when you register,

22:30

when you, let's say, take an example, when you go to a college for the first time for taking

22:34

admission, someone registers your profile as student. Do you remember?

22:40

someone senior person there who is an admin of the website they register your

22:45

profile as a student in the college portal so when they say i'm registering you as student what does

22:52

it mean as student so they are creating your profile and in the backend they have a list of

22:59

thing which a student can do does it make sense in back end they have listed down what all

23:07

operations a student can do

23:10

Now, when you do OTHN, let's say when you log in, folks think about it, see, visualize the flow,

23:17

when you open the website and you log in.

23:20

So I entered my ID, I entered my password, and the backend portal got to know, okay, this is Tanishk.

23:28

And what is the role of Tanishk?

23:30

Role of Tanishk is student.

23:32

And for student, they already know what operations are allowed to do.

23:37

That is authorization.

23:39

Does it make sense everyone?

23:40

Now are you clear between authentication and authorization?

23:46

Authorization, let's see, if you remove authorization, can you tell me what will happen?

23:51

Let's say if your website, if your backend server does not do authorization, what will happen?

23:55

Can anyone tell me?

23:57

Let's say if my backend server does not have authorization itself.

24:01

What will happen? Can anyone tell me, folks?

24:04

Take your time and let me know.

24:05

I want everyone to think again.

24:07

Take two minutes and then tell me.

24:10

If we remove very good Cheyhan's, very good Elvin.

24:25

Correct, Seyukta. Three people answered it very, three people answered it and all of three answered it correctly. Nice.

24:34

No, think about it, Manjou.

24:40

If you don't have authorization, then what will happen?

24:48

I would recommend everyone to answer it, folks.

24:52

Four people answered it.

24:54

Out of these three are correct.

24:55

I still want everyone to answer it.

24:58

If you will not think, you will not learn.

25:02

Someone, at least someone are putting answers.

25:05

People are not even putting answers.

25:10

Correct. See, if authorization is not there, that means if autzy is not happening on the backend server, that means there is no difference between teacher, between student, between principal, between the dean.

25:29

Everything will be same for the background server. Every user. Do you agree? Because there is no authorization.

25:37

Do you agree with me?

25:40

For the backend server, Tanish student is same, Mahesh teacher is same, Ram Dean is same, everyone is same.

25:47

That means everyone can hit any APIs. Does it make sense everyone? Can I get yes or no?

25:56

Is everyone clear? Can I get yes or no, folks?

26:04

I would need yes or no from everyone.

26:07

You people responded.

26:10

Please do let me know.

26:17

Correct, Elvin.

26:19

For login, when you do login and your backend gets to know, okay, Elvin logged in, that is authentication.

26:27

And then what Elvin can do, that is authorization.

26:32

Okay, and let me give you one example.

26:35

Have you used Google sign-in for other website when you go to other websites?

26:40

and you say, sign in using Google.

26:42

Have you tried that?

26:43

Sign in using Google?

26:46

Then have you ever wondered why sign?

26:50

Have you ever wondered when you do sign in using Google?

26:54

Have you ever thought, what if this website access my complete Gmail account and all of that?

27:00

Because I am giving my Google access, right?

27:03

I'm giving my email access.

27:05

Do you agree?

27:06

Have you ever wondered about it?

27:10

And that does not happen.

27:12

Why?

27:13

Because when you do sign-in using Google, have you ever read what it is asked for?

27:19

Let's say you go to some website and you do sign-in using Google.

27:23

They tell you what data they will access in points.

27:27

They ask you permissions and you have to tick-mark the permission.

27:31

By default, all the permission will be tick-marked.

27:34

That is authorization that you are giving them access that you can do these, these, these operations.

27:40

we understand now everyone we understand that is authorization can the hacker manipulate

27:50

the authority of the actions no because it is on backend server

27:55

corrections that sits in back end server in back end server in back end server we have

28:00

listed down now what student can do now

28:03

hacker cannot change that i have in my backend server listed down is there

28:09

it's a very beautiful concept so that's why i ask everyone to put questions

28:16

is everyone clear on this part anyone has any doubts take your time and let me know

28:21

anyone has any doubt folks okay now let's understand how this will be done

28:40

what if authentication is not present then service will not work right iman shu what is a

28:46

if authentication is not present that means login is not present if your login is not there how

28:50

website will work without

28:51

accounts you are getting my part what is authentication authentication is these sign up and

29:00

login right if authentication is not there that means sign up login is not there that means that is a

29:05

website without accounts which does not need accounts you're getting my part there are website

29:11

when you visit wikipedia wikipedia does not require sign in mandatory that there

29:17

authentication does not happen are you clear

29:21

man shu can we change or modify the authority later you cannot admin can write

29:31

chryan think about it it depends on who has the access to modify authority think about it when

29:37

you go to your college for the admission someone created your profile as a student and they listed down

29:45

what a student can do they can change they are the admin they have the access to the back end code they can

29:51

change okay now a student can do this also now student can do this also

29:56

make sense chryans are you clear let me know

30:07

admin is inside company owner what do you mean by that hanshu sorry i did not understood

30:16

shianj and himanshu let me know if you are clear then we will move forward

30:21

admin is like company owner don't think like this admin is the one who has the complete

30:34

access to back end code now it's not necessary the company owner will have the necessary s s code right

30:40

it can be any senior person who the ceu trust you understand

30:51

man show shianh are you clear can you drop yes or no she has yes but i mean once we will

30:57

create it on our app we can do right but if we will hand over that app to others they will be admin

31:02

then they can remove the arthur whoever has access to code they can do it yes as simple as that

31:11

whoever has access to code back end code they can change the authority of any role

31:15

see at the end who defines the authority of a rule think about our our website

31:21

we are creating we will have delivery partner every delivery partner will have some

31:25

roles right we will list down the authorization of delivery partners that what they can do

31:32

who is defining because we are defining because we have access to code correct shianz

31:37

whoever has access to code they can modify the authorization are you clear shian yes harish

31:45

got it they can remove r also from the website since we have only done that yes they can

31:52

whoever has access to code as simple as that where is this authorization happening tell me

31:58

this authorization happening is in our code only right in our code itself we have listed down

32:02

the operation that student will perform anyone can change that whoever has access to code

32:07

is everyone clear can i get yes or no now think about it how authentication

32:21

authorization will happen now we will understand that the important part is see how does the flow work

32:28

let's understand that okay the flow works that when you have when you are on the website okay let's say

32:37

you open any website today you open netflix dot com and focus on this one everyone

32:42

you open netflix dot com website for the first time it asks your sign-up form

32:53

where you enter email you enter your password

33:07

that and then you click sign up do you agree with me see now understand this very

33:16

important again the netflix dot com website that you open right that is for normal

33:24

users do you agree with me any sign up that you do from here you will be treated as a user do you

33:31

agree with me yes or no everyone this website when you

33:37

you do sign up this website hits an API to netflix server

33:48

netflix server will have a sign up API slash sign up user sign up user API let's say

33:56

since this website is for user it will hit the hit the sign up API for a normal user right

34:03

and it will take email and password together in the backend netflix will create that

34:09

tanishk as a normal user has come in correct everyone it will create an entry in the database

34:15

tanishk is a normal user and whose password hash is do you remember password hash that we talked about

34:23

password hash is this correct everyone so tanishk as a normal user has been created

34:30

do you agree so far so far everyone is clear

34:33

and then it says success sign-up is success do you agree sign-up is done

34:41

now what you do then you do okay sign-up is done then you will try to do login do you

34:47

agree with me you will try to do login here now let's understand how login will work

34:54

you will give email and you will give password that's how you log in

35:03

here you will hit slash login API whatever login API that you have created Netflix

35:09

server again what Netflix server will do it will check this email for this email it

35:17

will go to database and see for this email what is the password hash I got the password

35:24

hash I got the actual password in the request I will calculate the password hash of this

35:31

password and match both the passwords hash do you agree with you?

35:33

with me do you remember this we studied in the previous class i will calculate the hash of

35:37

this password and match it if it matched i will say login is successful do you agree with me

35:45

login is successful but now the interesting part comes in you told login is successful

35:54

but now when you open netflix home page you will try to search any movie then you will hit

36:01

search API the website

36:02

let's see you type search inquiry baram you type oi milgia something like this

36:08

oi space milgay and movie like this right so movie recommendation will come from netflix server only do you

36:16

agree with me but how netflix will know who is hitting this API tell me we have talked

36:24

about this earlier can anyone guess this comes to netflix server how netflix server will know who is

36:31

hitting this API from Netflix server but how you will know that who which

36:37

user is hitting this API right Alvin very good Alvin remembers it anyone else think about this

36:46

I have explained this plethora of times previously how Netflix server will know

36:54

Tanishk is hitting this API how they will know everyone user ID but where the user ID will

37:01

come from database database multiple users are there harish data is stored in

37:13

database no no i'm asking how it will know that this API is coming from tanishk first of all

37:20

anyone can hit this API how it will know tanishk is coming unique user ID but user ID will come

37:25

from where siva will you pass in request will you pass in request will you pass in request

37:31

like this user ID but then i can pass your user ID as well i can pass shiva user ID who is

37:38

stopping me but am i siva am i shiva no i am i not shiva then where this user ID will come from

37:48

folks remember we have that's what happens if you will not practice you will keep forgetting

37:56

i've talked we have talked about this multiple times

38:01

do you remember that when you do login you get a token a secret token that you should

38:12

not show to anyone else do you remember that i explained this and then this token will be

38:19

passed in all the APIs that you hit if you're hitting search API you will pass this token

38:28

and what backend server will do first it will receive this

38:31

token it will decrypt this token and in this token user is user id will be present

38:40

and through that it will find out okay this was tanishk this is actually tanishk now let me explain how

38:47

this whole process works this is called jwt token jwt tokens are a way to do authentication let me explain

38:57

folks understand one important thing when you are on your front end when you do login folks

39:07

very important again but focus on this okay this is your front end and this is your back end

39:16

when you are doing login for the first time slash login you are hitting

39:22

if your login is successful you will receive a jwt token what is jwt token what is jwt

39:27

token let me explain you jwt token basically back end server will say okay in login you

39:33

pass email and password right everyone and back and check the email and password with the

39:43

hashed password back and say okay it's correct back and want to return something to front end think

39:49

about it back end wants to return something to front end which can be used in next API calls but

39:57

if back end simply says user id then there's a issue back end if simply

40:03

return user ID then think about this anyone can pass this user ID I can pass

40:09

shiva user ID in the next API call let's when frontend makes a search API call

40:14

I can pass shiva user ID and Netflix will say okay this is Shiva this is

40:21

wrong right do you agree with me do you agree with me

40:27

right then what will back end will do back end says okay i got this part you are correct right

40:36

now i have checked your email and password that means you are you who are trying to be correct you are

40:43

actually tanish you know the tanish password tannish email you are actually tarnished so i am giving you a secret

40:49

token don't show it to anyone else this belongs to you back end says i am giving you a secret token

40:57

don't show it to anyone this only belongs to you now what this token will be this token is

41:04

nothing but back and creates a jason in that it puts data like this user id is tanishk

41:13

and any other data it want to put let's say it want to put some other data let's say it want to put some

41:16

other data let's say age and etc it want to put anything else etc etc etc right now i will show

41:24

you other thing it puts expiry also but right now i will

41:27

not explain you that then can back and send this jason in response will that fix the issue

41:36

can back and send that jason in the response will that fix the issue any ideas anyone it will not

41:43

fix against anyone can send that jason i will say user id is siva again what what what did

41:51

fix nothing is fixed that's why what back end does

41:57

it encrypts so back end has a private key

42:04

private key is basically this key is not known to anyone else okay this is not known to anyone else

42:13

only back end server knows this private key it has generated one very big key very big number of

42:18

key it encrypts folks think about it it will take this jason and it will encrypt do you know the

42:27

meaning of encryption encryption is it will put it will take this jason and convert to some random

42:34

characters like this random string not readable string like this encrypted no one can understand what is

42:40

written here what it encrypts using this private key now it will send this in the response

42:49

as a token now tell me can anyone read this token and understand anything can anyone read this token and

42:56

understand anything no it's a random characters it's not readable at all now what i will

43:04

do now the expectation is that the front end any API call that you make tomorrow any day pass this token

43:13

back in this API call now what will happen as soon as you make the search API call with this

43:20

token what netflix server will do netflix server will say first let me check do do you have

43:26

the token okay you have the token let me decrypt the token using the same private key you

43:32

remember this key using which it encrypted it encrypted using this private key it will decrypt

43:40

the token using the same private key if it's decrypt if it's got decrypted that means yes this

43:47

token was issued by netflix server and this token will convert it to back to jason which will have what

43:54

everyone user id tanishk age 24 do you understand now it got this token

44:04

netflix server using the same private key it decrypted the token if the

44:09

decryption is successful that means yes this token was issued by netflix.com

44:14

and that after decryption you get the jason back from this you will read what everyone

44:19

user id tanish and then you will return tanishk data back

44:24

do you understand anywhere can you say can you change the user ID is it possible

44:30

anywhere to change the user ID in this flow let me know anywhere is it possible to

44:35

change the user ID no no one can change if you change anything in this

44:41

token that means it will not decrypt then do you agree with me if you change in

44:47

anything in this random character then Netflix server will not be able to

44:51

decrypt it itself Netflix server will reject the request it will say

44:54

someone has changed the token i am not able to decrypt it if i would have issued

45:01

this token i would be able to decrypt it also but someone has changed any character in this i am

45:06

not able to decrypt it does it make sense can i get yes or no folks

45:16

it will generate different token every time or can we use same token for login it's a good

45:21

question i will come to that in a minute

45:23

shiva says question does private keys generated every time and sent to user private

45:28

key is never sent to user private key is private the name itself is private if you give

45:33

private key to the user user can generate the token

45:35

shiva if you give private key to the user user will it send generate the token no

45:42

you understand shiva private key is the one which is private to netflix server

45:51

that they are generating the token if you give the key itself to user user

45:54

will generate any token i can generate token for shiva also then are you clear

46:02

let me know shiva quickly in chat but the user is no user is not decrypting

46:11

server is decrypting when did i say user is decrypting why user will decrypt the token

46:17

you got the token user got the token user sent the token in the next eight

46:21

call please focus on the flow i wrote now here

46:25

you are sending the token back in the next API call then Netflix server receives

46:31

the token decrypt the token and find out okay Tanishk is making the API call

46:35

are you clear yes or no Shiva quickly that's why when I'm teaching please

46:43

focus then ask questions later so change password then new token will be generated yes

46:51

whenever you change the password new token is generated correct these are saved under

46:57

browser cookies shiva are you clear can you let me know yes or no no no you are not clear

47:08

which part is not clear can you let me know you have to type what part is not clear how does the

47:14

server know that a token belongs to a particular user it decrypts unshul see

47:21

Think about it. What token it gave? What is token?

47:25

Use a backend server when you logged in, it created this JSON.

47:29

You also focus on this, Shiva, this part.

47:31

When you log in, you gave email and password.

47:34

Correct Anshul Shiva, let me know yes or no quickly.

47:36

I would need buy your end quickly.

47:38

Shiva, this part is clear.

47:42

Can you let me know, quickly?

47:44

Log in you are doing email password. You got it.

47:47

Backend server got the email password.

47:49

It created this JSON. User ID.

47:50

this JSON, user ID and age.

47:55

Then what it will do?

47:56

It cannot give this JSON back.

47:58

Because anyone can give this, then anyone can change this user ID.

48:03

It will, it will encrypt this JSON using a private key.

48:07

Makes sense?

48:08

Using a private key, it will encrypt this station.

48:11

It will convert it to this random text.

48:13

Are you clear, unshul and Shiva, this part?

48:16

Why did it do encryption?

48:18

Because now you can give this back.

48:20

No one can change anything in this.

48:23

No one can read it. No one can change it.

48:25

If anyone changes it, I will get to know.

48:27

I will not be able to decrypt it.

48:29

Netflix will not be able to decrypt it this token back again.

48:32

Do you agree?

48:33

Anshul and Shiva, quickly in chat.

48:36

Think about this.

48:37

Now front end had got the token.

48:39

You understand?

48:40

Frontend has got the token.

48:42

This token is not readable by anyone.

48:45

Do you agree with me, Anshul?

48:47

This token is not readable by anyone.

48:49

This is incorrect.

48:50

Do you understand this, Anshul? Why you are in?

48:59

Anshu, you would have to let me know in chat.

49:08

Anshuil, are you there?

49:10

Okay, let's quickly drop yes or no, no.

49:13

So you have got the encrypted token.

49:15

No one can read it.

49:16

The next API call you a frontend makes, let's say slash search API.

49:20

I call. It will pass the same token here. Right? Now, this token will be passed to

49:27

backend server in slash search API call. Search API call will say, back end server will

49:31

say, okay, you are making search API call. First, let me understand who are you? How it will

49:36

understand? It will read the token. A token is encrypted. Netflix server will say, if this

49:43

token is created by me, I will be able to decrypt it also using the private key, same private key.

49:50

Netflix server says, give me this token. Let me decrypt it. If I'm able to decrypt it, then it's a Netflix token. Okay? Decryption is successful. Then it sees this JSON came back. After decryption, you will get the same JSON back. Do you agree? In this user ID is there, Tanish. It understands, okay. You are tarnished actually and you are correct. Now, are you clear?

50:15

Shiva, are you clear? Decryption? No, front end will never do decryption.

50:20

why frontend will do decryption?

50:22

Your backend server in the next API calls, your backend server has to understand who are you?

50:29

It gets to know by decrypting the token. Are you clear? Can I get yes or no, everyone in chat?

50:36

I would need Y or N from everyone?

50:39

Backend will do encryption, decryption, correct. This is how authentication work. Are you clear authentication?

50:50

This is authentication using which your backend server gets to know who are you?

50:57

Is everyone super clear with authentication?

51:00

Take your time and let me know. Everyone is clear with authentication.

51:09

Should I show you? There is a website where I can show you exactly this, how the tokens are created.

51:18

Okay. Let me go to the browser. Are you able to see the screen, folks? Now let me show you.

51:42

Do you see this website? So if you see this website. So if you see, if you see one image,

51:48

important thing. This is the token right now. You might ask her what is this token? What is the

51:52

information stored in this token? Now let me show you. There are important parts in this JWT.

52:00

First, do you see this part? This is algorithm, encryption algorithm type is JWT. You are mentioning,

52:06

there are thousand types of encryption algorithm available in the world. We are using HS-256. This is

52:13

encryption algorithm, nothing extra. But do you see this important?

52:18

information. What does it say everyone? Decoded payload. What does it mean? Can anyone

52:23

tell me? What does it mean? Any ideas? That this token, after decryption, actually is this value.

52:33

You understand? After decryption, this token is actually this. You understand, folks? Let me

52:39

know. You are getting this part? Now let me show you JWT encoder. Encoder means encryption.

52:46

Let's say I remove this data.

52:48

I want to encrypt only this data, user ID.

52:55

Do you see token is generated? My token?

53:00

Everyone sees that? And where is the private key? Do you see this private key?

53:06

Everyone sees this secret, private key?

53:09

A string secret at least. This is the private key that we are using. You can change this private key and the token will change.

53:15

Let me show you.

53:18

Tanishk private key. Do you see token is changing based on the private key, everyone? Tanishk private key. Are you seeing in the side here? Focus on this.

53:26

I am changing the private key. Token is changing.

53:30

Now give this token to anyone else. Can you let me know? Can anyone decryp this token? It's never possible to decrypt this token.

53:40

Let me show you. Do you see this decoder and encoder? Encoder is encryption. Decoder is decryption. Let me open the decryption side by side.

53:48

Here's the decryption. I will give the token here.

53:52

You see this?

53:54

Important information is it decrypted to user ID, Tanish, because it's using the same hash.

54:01

Same secret is being used. It's able to decrypt. You see this? I gave the token and the decryption is successful.

54:09

Brutforce method can be used to decrypt it? No, it will take millions of years.

54:14

It will take millions of years to decrypt it.

54:18

Using brute force. Make sense, Shiva?

54:22

Is everyone clear, folks? Please do let me know. Do you understand JWT tokens? Anyone has any doubts?

54:29

Let me know. Yes, Bitcoin also uses the same idea.

54:35

Anyone has any doubts? Let me know. Are you clear with authentication? Authent?

54:41

In the Fast API backend server, whenever someone will do login, we will take the data, we will create a

54:47

a JWT token.

54:50

But if we have little knowledge about token, so it will not take that. No, no, no, no, Shiva.

54:55

You have any knowledge, you will take, you do not understand. Okay, let me explain you. You don't

55:00

have that knowledge right now. When you write a brute force mechanism, you see this HS-256 algorithm?

55:09

It has trillions of combinations to generate a record. Now, you have any knowledge, write a brute force.

55:17

course code. It will take millions of years to generate it. You got it? This has trillions

55:23

of combination, this algorithm. The whole world is working on JWT. You're understanding?

55:31

The whole world is working on JWT. So you can understand how hard is to do brute force on this.

55:39

Are you clear? Let me know. Yes, we will implement this in our upcoming project, the JWT. Is that part

55:47

to everyone, can I get yes or no from everyone in chat?

56:17

is clear to everyone.

56:20

OTHG is simple that we will talk about, but OTHN is complex. OZ is a bit simple.

56:29

Tell me, folks, anyone has any doubts? So inside this, what information?

56:34

You will have user ID. You can store role as well.

56:40

Like this. You understand. And your backend server will decrypt it and understand, okay, who is the user,

56:47

who is the role?

56:49

Is that clear?

57:01

Can AI tool also decode a JWT token and read it?

57:04

No, they cannot, until and unless they don't know the secret key, no one can decode.

57:11

You are not getting this part.

57:13

Take the seriousness of it.

57:15

The whole world is using JWT token.

57:17

Any website that you are using, they are using EJWT.

57:23

You think everyone is able to get into their backend servers, no right?

57:29

It's very, there are trillions. You understand the meaning of trillion. You are not able to visualize that.

57:36

Any brute force code you write, nothing can happen in this.

57:41

Yes, Supa base also. Forget about super base. I'm saying Google, Amazon, Uber, all of them uses ZWRWR.

57:47

But you decode it just now? Because I know the secret key, no. Elvin, you're not understanding.

57:53

I know the secret key. No, I created my secret key.

58:01

You got it, Elvin? The private key that we are talking about, the secret key, why will I tell to anyone?

58:13

Okay, you are clear. Anyone else has any doubts?

58:17

Let me know, folks.

58:21

Does anyone else has any doubts in this?

58:26

Okay, everyone else has any doubts in this?

58:32

Okay, everyone is clear then?

58:47

or rail fans they are simple they can yeah simple why you why anyone in production

58:52

will use simple i can use my algorithm which is very dumb algorithm right shiva anyone can

58:59

decrypt that algorithm i can write my algorithm also which is dumb algorithm but why anyone will do in

59:05

production no one want to have their get their company hacked right

59:11

you're getting my part will you want your company to be hagged by using some other

59:19

random algorithm no right you will do your research that's why this is a very good algorithm hs 256 most

59:26

of the company uses this see it's a systematic cryptographic algorithm used to sign this

59:33

jwt it's a very popular algorithm very high combination algorithm

59:41

Correct. Is it clear to everyone now? Let me know.

59:52

Are you clear? Anyone has any doubts in this? Let me know, folks.

1:0:02

Shiva says, but if we know something about private key, then we can understand how to...

1:0:10

you are not first first listen everyone when i'm answering each other's doubt you have to listen to

1:0:17

doubts also why you will expose your private key private key is supposed to be private you are not

1:0:22

understanding the meaning of private why you will know private how will you know private

1:0:31

why someone will tell you tell them their private key to you no right you have to understand i

1:0:39

i explained this to someone else you have to listen to each other's doubt as well

1:0:42

that's why how you will learn right but hackers do observe that only no they cannot

1:0:49

observe how will they observe this is back-end data no shiva

1:0:57

do you think amazon is hacked google is hacked these companies are hacked why they are not hacked

1:1:02

hacker can get their private key how will they get it that's why i'm saying if you use

1:1:13

some random shitty algorithm then you will be hacked you're getting if you use some random shitty algorithm

1:1:21

which is very easy to debug then you will be hacked obviously are you clear sheva let me know

1:1:32

get head when their employees leaks the key or they are using a very bad

1:1:36

algorithm it's everyone clear let me know are you clear shiva are you clear

1:2:02

Cool then. Now we will start with Ozzy, but before that we will take a small break and then we will get started.

1:2:13

Damini says, sir, my question about token, will it generate different token every time or we can use same token?

1:2:20

You don't have to use token, your website will automatically do it for you, Damini. You don't have to pass by your hand.

1:2:27

Your website will automatically do it. Every token has an expiry. When they issue a token to you,

1:2:32

they put an expiry of, let's say, 10 hours.

1:2:35

After 10 hours, they refresh the token.

1:2:37

They give you, take the old token and give a new token to you.

1:2:40

That all your website do automatically.

1:2:47

Okay. Cool.

1:2:51

Okay, folks.

1:2:53

Let's take a small break and get some water.

1:2:55

We will start at 918.

1:2:58

Let's be back at 918.

1:3:02

Thank you.

1:3:32

Thank you.

1:4:02

Thank you.

1:4:32

Thank you.

1:5:02

Thank you.

1:5:32

Thank you.

1:6:02

Thank you.

1:6:32

Thank you.

1:7:02

Thank you.

1:7:32

Thank you.

1:8:02

Thank you.

1:8:32

Thank you.

1:9:02

Thank you.

1:9:32

Thank you

1:10:02

Thank you

1:10:32

Thank you

1:11:02

Thank you

1:11:32

Thank you

1:12:02

Thank you

1:12:32

Thank you

1:13:02

Thank you

1:13:32

Thank you

1:14:02

Thank you

1:18:02

Is everyone back

1:18:06

Is everyone back,

1:18:09

Is everyone back,

1:18:13

folks,

1:18:15

Is everyone back?

1:18:17

Is everyone back?

1:18:19

Should we get started?

1:18:21

Okay. So now coming to authorization, authorization,

1:18:34

authorization is much easier that once you have figured out the role of a user, right?

1:18:39

You have figured out who is calling you.

1:18:41

That that is clear everyone.

1:18:43

That now we know who is calling me using Authen.

1:18:46

Once you have figured out who is calling you.

1:18:48

So based on the role of that person,

1:18:51

In the database, I can have a table which represents which role can do which type of operation.

1:18:59

Do you understand?

1:19:01

So a very basic simple table can be, if I were to give you an example, a very simple table, very basic simple table, could be like this,

1:19:10

where it mentioned role and operation.

1:19:18

Let's say delete student operations.

1:19:21

colon let's say add operation update operation like this and let's say for our restaurant update menu operation

1:19:33

update menu so for student rule for normal user role what do you think for normal user rule

1:19:41

update menu will be true or false everyone for normal user rule update menu will be true or false

1:19:47

false it cannot do right but for a

1:19:51

a restaurant owner role, restaurant owner role, this will be true.

1:19:56

Do you understand?

1:19:57

For delivery partner, this will be false.

1:20:00

Now, if you have this table for all the operation like this, whenever someone hits,

1:20:06

let's say someone hits an update, let's say someone hit a put API slash menu.

1:20:12

When someone hits a put API slash menu, that means they want to update,

1:20:17

before you allow the update, you will check that whoever is hit,

1:20:21

its role, does it allow update menu or not? Do you agree? Whoever is hitting, let's say

1:20:29

Tanishki is hitting. What is the role of Tanish? Let's say Tanish's role is user. Can, I will go to this

1:20:34

table, Ozzy table, in that can Tanishki user. Basically, normal user, Tanishki is a normal user.

1:20:41

User rule. Can do update menu? False. It cannot do. So I will not allow this operations. Does that make

1:20:47

sense? Everyone is clear with Ozji. Let me know.

1:20:51

Folks, are you clear with Ozzy?

1:21:04

Is everyone clear with Ozzie? Again, Shiva, see, now you are not focusing on Ozzy fit.

1:21:08

Again, now you will ask later, what is Ozzy? You are asking different questions.

1:21:14

That's why I say, whatever is being, not focus on that first.

1:21:19

Okay.

1:21:19

AAS alike, Exor and End combination keys to encrypt and decrypt. It works on 64-bit.

1:21:25

But as to do it. Yes, correct. Ever. Okay.

1:21:30

Anyone else has any doubts? Ozzy is clear to everyone.

1:21:34

Tell me, folks.

1:21:37

Ozzy is much easier then. Once you have figured out the user or then, you can do Ozzy easily.

1:21:44

Anyone has any doubt in Ozzy?

1:21:48

Take your time and let you.

1:21:49

me know. Okay, everyone is clear with authenticity. So now should we start thinking about

1:21:56

bit of our APIs. What do you think? Should we do a bit of our API design?

1:22:07

Everyone, I don't see anything in chat. Okay. See, API

1:22:19

I think is much clear. Think about it what type of APIs we will need.

1:22:24

First, we will need auth APIs, right? Let's discuss what auth APIs you will need.

1:22:33

Us, so register API, basically sign up API.

1:22:38

Slash auth slash auth slash register. Do you agree with me? This is a sign up API.

1:22:43

If user want to sign up on our website, then for login, we will have slash

1:22:49

or slash login for login APIs whenever people want to do login.

1:22:56

Does it make sense? Can I get yes or no everyone in chat?

1:22:59

So far these are two clear. This is sign up API. This is login API that our website will need.

1:23:04

Then we will have another API that is an interesting one slash auth refresh. Can anyone guess?

1:23:11

I talked about this just a bit while. I think someone asked this question. I think Damini asked this question and I talked about it.

1:23:18

what this API might be for?

1:23:21

Or refreshing the token. Correct. So every token that you get has an expiry.

1:23:26

So you can take the token and refresh that token with a new token.

1:23:31

You can give the old token in this and it will give you a new token back.

1:23:35

So these are our authentication APIs. Then we will have user API.

1:23:40

Okay? User API, Restaurant API, menu API, delivery API, delivery API.

1:23:45

Okay. Now first let's create a user API.

1:23:48

First user API that I will create is simple get slash user slash me.

1:23:57

If you hit this API, you will get your profile detail.

1:24:01

Makes sense?

1:24:02

You will get your profile detail.

1:24:04

Who are you?

1:24:05

What is your name and all of that?

1:24:06

You will pass a token with this.

1:24:08

Right?

1:24:08

When you hit this API, you will pass a token.

1:24:10

Server will get to know from the token.

1:24:12

Who are you?

1:24:13

From that, it will get the data and return you the data.

1:24:15

Whenever you hit slash user slash me.

1:24:17

Then you have for normal admin person, admin person can find any user's detail.

1:24:23

Do you agree with me?

1:24:25

Admin can find any user detail.

1:24:27

That will be ID.

1:24:28

They can pass ID and they can get any user detail.

1:24:31

But this will be admin API.

1:24:33

Makes sense.

1:24:33

How will you know whether this is admin or not?

1:24:36

From the token.

1:24:38

From the token, you will get the person.

1:24:40

If that person role is admin, then you will allow this API.

1:24:43

Makes sense, everyone?

1:24:45

From that token, you will get ID.

1:24:47

for that ID, you will find the role in the user's table.

1:24:51

You will know, okay, the role is admin.

1:24:53

Admin can do any operation.

1:24:54

Is that clear?

1:24:56

Can I get yes or no?

1:24:58

Everyone quickly in chat.

1:25:03

Quickly in chat, everyone?

1:25:05

Correct.

1:25:06

Similarly, you will have put and put API, right?

1:25:09

Patch, we can say put or patch API.

1:25:13

Admin can update the user slash users.

1:25:17

Slash ID admin can delete also, which is same.

1:25:20

I will just type it like this.

1:25:22

Right?

1:25:23

Then we have another API.

1:25:25

These are users API.

1:25:27

It seems to be clear.

1:25:27

Then we will have restaurant API.

1:25:30

Can anyone tell me what are the restaurant APIs that we will have?

1:25:35

Let's see who can get it.

1:25:37

What type of APIs we will have in restaurant APIs?

1:25:42

Let's see who can get it.

1:25:45

We will come to Mani, Arish.

1:25:46

One by one, we will.

1:25:47

will go no restaurant API will be what what yes first will we create restaurant

1:25:55

API basically post slash restaurant whenever a new restaurant come then admin can do

1:26:02

correct everyone admin will create the restaurant that is post restaurant API similarly

1:26:08

admin can patch and pop the restaurant do you agree it can delete the restaurant

1:26:14

do you agree with me?

1:26:17

can do all of this.

1:26:20

Admin can get any data, any restaurant data, how it will do, restaurant slash ID.

1:26:30

Does that make sense? Can I get yes or no everyone in chat?

1:26:35

Okay. So these are the basic APIs that we are listing based on when we actually code them up,

1:26:40

we might change them a bit. Whenever we feel like, okay, some other APIs also needed. Now we will have

1:26:47

menu API in menu API for each restaurant, you will get the menu.

1:26:53

So for first, let's say if you want to get some restaurant menu, you will do get API, you will say

1:27:00

get slash restaurant, which restaurant menu do you want?

1:27:05

So you will type slash ID, this restaurant ID menu.

1:27:10

You will get the menu of that restaurant.

1:27:11

Is that clear?

1:27:14

Let me know.

1:27:16

Is that clear?

1:27:17

of the menu, then you will come for each menu, if you want to get, let's say, item of that menu,

1:27:26

you will do get slash whatever is the menu in that menu. What are the items? You can say

1:27:37

ID. You will get menu items. Make sense everyone. Yes or no? Quickly. If you want to

1:27:46

Put update patch. That can happen. Delete can happen. That admin will do.

1:27:54

What about delivery? We will come to that. Arish, we will go one by one. No.

1:27:59

Should I put all the APIs like this immediately? We are going category by category, right?

1:28:07

Okay. So menu is done. Then we will come to orders API.

1:28:13

Orders will be there. You can do get orders slash orders.

1:28:16

or our user, what all orders are there. Then you can update them. You can create a order,

1:28:24

post, delete and patch. Update the order, create the order, delete the order. And then you can have

1:28:34

order status as well. Get order status. So you can say slash order ID, tell me the status of

1:28:42

that. Correct. It will tell you the order status.

1:28:46

the ID which you provide for that what is the order status right now. Then you will

1:28:51

have delivery APIs. Now delivery API will be first you will have what all delivery persons are

1:29:00

available so you can say deliveries availability. This will be a get API. It will tell you all

1:29:10

the delivery which are all the delivery persons which are available. Then you will have a sign. So you will

1:29:15

to post, it will assign you the delivery. You can say deliveries

1:29:21

slash assign. In the body, you will pass the delivery partner ID and the order ID. It will be

1:29:27

assigned using this API. Then you will have any delivery data you want. You can say get slash delivery.

1:29:36

And then you pass ID. Does that make sense everyone?

1:29:45

Okay. And then what you will have, if you want any delivery status, you can have get

1:29:53

slash delivery. This ID status. Tell me this delivery status. Does that make sense? So these type of,

1:30:03

I hope you are actually people have got it. These are not the actual final APIs, but you got the idea,

1:30:09

right? Every type of API will have put, patch, delete, these kind of things. Is that clear?

1:30:15

For menu, there will be no post API. There will be.

1:30:19

So as I told you, right? I am not writing down all the things, but it is obvious. You will create the API, right?

1:30:25

Otherwise, how many will be created? Correct.

1:30:30

ID is the order number. Correct, Himanshu. Order ID. For menu, I think this is answered.

1:30:38

Sreehan, I think your question is also was the same. It's answered, right?

1:30:42

Everyone is clear. So these are just to give you an idea.

1:30:45

I we already know right that if you are having a menu if we have patch get and delete obviously post will also be there otherwise

1:30:54

manual will not be created itself do you agree with me yes or no correct similarly for reviews we

1:31:03

will have the API but it will be very simple crud right simple crud if you want to create a review you will say for

1:31:11

which order ID post slash review like this. Correct? This is how you post a review.

1:31:21

And the other API, the last API that we will have will be the AI APIs. Do you remember we

1:31:28

wanted to create an AI API API that gives recommendations? It will be get slash AI

1:31:33

recommendations. This will give you the recommendations of the product, right?

1:31:41

And then if you want to chat, we will see whether we will implement chat or not.

1:31:46

But for now, if I want to chat, I will have a slash AI chat API.

1:31:50

This will not be get. This will be post because I will be sending messages.

1:31:55

Is that clear to everyone? Can I get yes or no?

1:31:59

Take your time and let me know. Are you clear with the APIs?

1:32:06

Anyone has any doubts in this? Please do let me know, folks. Does that make sense?

1:32:11

Anyone has any doubts in this? Do let me know.

1:32:20

Okay. So once we have created slash delivery slash ID status won't work. Why?

1:32:28

Why it won't work, Alvin? What are your thought?

1:32:35

Let me know. What are you thinking?

1:32:37

slash AI slash recommendation is there.

1:32:42

What do you mean by that?

1:32:43

Sorry.

1:32:44

Yes, it is there.

1:32:45

I want you.

1:32:48

Like, what is your question in this?

1:32:52

When we pass ID in query params, slash status will also pass as

1:32:56

no, no, no.

1:32:58

This will be separate API path, Helvin.

1:33:01

This is completely feasible.

1:33:03

Query param goes in slash delivery itself.

1:33:07

i will show you your doubt is valid but i will show you it will work

1:33:14

correct harish we will suggest on the previous order or it's a i slash restaurant we use

1:33:21

a i for no say i recommendation this is a i recommendation for recommending products

1:33:29

you got it okay everyone is clear

1:33:37

So once we create these APIs, we will have to ensure our security as well.

1:33:44

How will we do that?

1:33:46

If you remember, what if one user is starting millions of requests to our server?

1:33:51

It will completely take down our server. Do you agree?

1:33:55

If one will, if one user starts, let's say one bad user is there with bad intent, it will

1:34:01

start hitting millions of requests to our server. It will take down our complete server.

1:34:07

Correct? That's where we will ensure that rate limiting is there. The throttling is there. Do you remember throttling? We have talked about, I think, multiple times now.

1:34:16

Yes, Manshu, it's for chat.

1:34:21

Correct? So we will also implement throttling. We will implement throttling. We will say that these many API calls are allowed per second.

1:34:31

More than this will be rate limited. You will get a error. That we will make a error. That we will make.

1:34:37

sure because we are working on a good project, so we want to learn as much as we can.

1:34:42

That is the game, right? We will implement as much as interesting things we can build.

1:34:47

So we will implement trotling as well, where we will define the limits that everyone can call

1:34:52

these many API calls per second, no more than that is allowed. Yes, we will put limitations.

1:35:00

Is that clear? Is everyone clear on this part? So today we are all. So today we are all

1:35:07

almost done with our designing part, whatever things we had to design. We are almost done

1:35:13

with the design part. In the next class, we will be starting with implementation. Most of the things

1:35:20

we have already thought through. And this is what happens in a real life project as well. When you're

1:35:24

working on a big project in a company, first you will think through, design through,

1:35:29

list down things so that while implementation, nothing should go wrong. Right. That is the idea.

1:35:37

Does that make sense everyone? Is that clear? So if you see, sir, mostly where we will rate limit. I mean, what kind, every kind of API will have a rate limit. No API will be there which will not have any rate limit. Any production company that you use today, every API has a rate limit. They cannot keep it open. They cannot keep it open because,

1:36:07

any hacker, any bad person can take the server down.

1:36:13

Make sense.

1:36:16

Okay. So if you see, these were the things that we wanted to cover today, the complete part.

1:36:22

We completed the API endpoints, the request is for structure,

1:36:25

authentication, security, throttling and all of that. So, trust me, when you are building this,

1:36:33

but if you are not practicing folks, this project is very,

1:36:37

with very vague, it has multiple components, multiple interesting things. If you are not

1:36:43

practicing folks, trust me, you will not understand this. It's very hard to understand if you are

1:36:49

not practicing daily for this project. At the end of the project, you might not, you might be like,

1:36:55

sir, I do not understand anything. I don't want you in this state. So please practice folks. Okay. Did you

1:37:02

enjoy today's class? Did you enjoy today's concept, first of all? Authentication, authorization,

1:37:07

that? Did you enjoy folks? Did you find it useful? I hope you did because this will be used

1:37:16

in any company you join. Whatever company you will be joining, you will have to have authentic

1:37:24

authorization. No company is there which will not do authentication authorization. These are security

1:37:29

concept, not back-end engineer concept, Harish. Okay.

1:37:37

Cool. Okay, I think then we can start with poll.

1:37:44

Debu, let's start with pull.

1:37:50

Okay, we do require, see, think about it.

1:37:58

In engineering, millions of things are there, which I can do in this project.

1:38:03

But do we do, do you think we will do millions of things?

1:38:07

There are literally millions of things I can add in this project.

1:38:11

But will we do all those million things right now? No, we are in the learning phase.

1:38:15

So we will learn the required things right now. You understand?

1:38:19

These headers are important, but these are not for you right now. You understand?

1:38:25

You are not understanding. See, engineering, why do you think, okay, think about it. Let me give you in this way.

1:38:31

In engineers, there are SD1s, SD2, SD3, principal engineers also, which are 22.

1:38:37

20 years of experience. Do you think you want to learn that thing right now? No, right?

1:38:45

It goes in a phase. You learn in a phase. You can't learn. I can't bombard you with

1:38:51

millions of things today. You will not understand any of the thing. You are getting my part?

1:38:57

That's why it's not needed for now, those headers and all of that.

1:39:03

Cool folks. The four poll is launched.

1:39:07

Can everyone please complete the poll? It's a single click feedback fold. Take your time.

1:39:13

Everyone. If you enjoyed the class, do let us know in the feedback poll.

1:39:34

Okay, I think we can start with the quiz. Over to you, Debou.

1:39:37

Thank you. Hey everyone guys, please fill the feedback poll quickly and then we'll start in next two minutes.

1:40:07

Thank you.

1:40:37

Thank you.

1:41:07

Thank you.

1:41:37

Thank you.

1:42:07

Thank you.

1:42:37

Hey, sorry, I was talking in a minute.

1:42:46

So should you start, guys, are you good to go.

1:42:48

Are you good to go?

1:42:51

Yes.

1:42:54

Okay, perfect.

1:42:56

I hope everyone joined right?

1:42:58

Okay, perfect.

1:43:00

Let's start guys.

1:43:01

Let's start with the first questions.

1:43:02

What is the purpose of?

1:43:06

What is the purpose of request validation in an API?

1:43:13

I hope we did multiple times these things and we discussed this multiple times. So I hope everyone

1:43:22

should know this. Okay, perfect. Everyone answered it correct to verify incoming data

1:43:28

before processing, right? Before actually write in our database. So we should

1:43:36

process the actual request.

1:43:39

Okay, here is a little board.

1:43:43

Let's go for the next question.

1:43:51

Okay, what is the primary purpose of rate limiting in an API?

1:44:03

Okay, perfect everyone put it.

1:44:08

And all of you guys are correct to restrict the number of requests within a specific time, right?

1:44:15

It should not to authenticate the user.

1:44:19

This is the different concept, authentication and authorization.

1:44:23

But rate limiting, we are putting in an API rate.

1:44:27

So to stick the API within a specific timeframe.

1:44:31

Take you, perfect.

1:44:32

Perfect.

1:44:33

Here is a little bit, guys.

1:44:35

For the second questions.

1:44:39

Okay, let's go next.

1:44:43

Okay, here it is.

1:44:49

Why should login in point have strict rate limit?

1:44:53

So again the questions from rate limit.

1:44:57

But this is the generic questions. I hope everyone should answer it correctly.

1:45:02

Perfect. To prevent the repeated password gassing attempt, right?

1:45:06

So there is a different type of attack can happen in our API like brute force attack or DDoS attack, right?

1:45:17

So you can search about it, what exactly it is and how it works.

1:45:21

So to prevent this type of issues, we have the rate limit concept.

1:45:32

Take here is the little vote. Let's go next.

1:45:37

What is the purpose of password has seen?

1:45:43

Okay, everyone voted.

1:45:55

Okay, so I hope you guys know what exactly.

1:45:59

I hope you guys know what exactly the password has seen and why we need this.

1:46:04

So when you type any password in any website, so we should not store the exact password on the database, right?

1:46:12

So that maybe user security can be compromised for that, right?

1:46:18

So that's how we just stored a hash in our database and what is the purpose of it?

1:46:24

To store the password securely without storing with their original values, right?

1:46:28

right? It is not non-reversible. So once your password is hased, then you

1:46:35

you can't reverse that password in the original value. Okay, there's a little about.

1:46:42

Yes? Yes. Let's go for the next question and the last question.

1:46:53

What is the main difference between authentication and authorization and authorization? And this is the

1:46:58

this is the most important interview questions guys. So I hope everyone should know this and everyone should search about it.

1:47:08

One of the most important interview questions guys.

1:47:11

So you guys voted these two options.

1:47:14

Authentications verify identity, authorization check the permissions. Okay.

1:47:19

And another one voted authentication check the permissions, authorization verify the identity.

1:47:24

This is the completely opposite right?

1:47:27

So authentication, for example, you try to enter some club maybe, right?

1:47:37

So do you have the coupon with you? If you have the coupon, then only you can enter the club.

1:47:44

Now once you enter the club, then what exactly the permission you have in that club, right?

1:47:51

In a club, there might be different, different activities that can have, right?

1:47:56

So which kind of activities you have the permissions?

1:48:01

So that is what the role or authorization, right?

1:48:05

In a club, there might be different role like admin, there can be a normal user, right?

1:48:13

So you can think about like this way, this kind of analogy, and you will understand better.

1:48:19

Okay, okay.

1:48:21

Cool, I think that's all. Here is the final little bit about.

1:48:25

Here is the final leaderboard.

1:48:27

Right? And who is this person?

1:48:32

Okay, Sanjuta. Okay, well done.

1:48:38

So that's all guys for the quiz.

1:48:42

If you have anything else to discuss, you can put it in chat.

1:48:46

Else we can end the session.

1:48:48

Thank you so much everyone for joining in.

1:48:55

Thank you.