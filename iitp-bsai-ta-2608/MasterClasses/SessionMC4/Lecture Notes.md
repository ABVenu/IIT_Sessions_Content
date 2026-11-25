# Masterclass: AWS Deployment

## What You Will Learn in This Session

You have already built **web** products: pages with **HTML**, **CSS**, and **JavaScript**, interactive screens with **React**, and backends with **FastAPI** talking to **SQL**. Those apps still run on **your** laptop — React on something like `localhost:5173`, FastAPI on `localhost:8000`, the database on the same machine. A classmate in another city cannot open any of that.

A React screen and a FastAPI route that only you can click are a rehearsal. This lesson builds the **full mental model** of how that product lives on the internet: why a “simple” deploy fails, what the **cloud** is, why **AWS** is one **brand** among others, and what each major AWS piece is for.

By the end you should feel that AWS is no longer a fog of product names. Practice (clicking a console, pushing an image) is what remains. The **names, jobs, and dangers** belong in your head after this sitting.

In this session, you will:

- See why a simple backend “deploy” (laptop, home Wi-Fi, copy-paste to a PC) will not work
- Name **deployment** and **cloud computing** as ideas, not as one company
- Treat **AWS**, **Azure**, **GCP**, and others as **brands** of the same idea
- Explain **IAM**: root, users, groups, roles, policies, access keys, and why they exist
- Explain what **EC2**, **S3**, **ECR**, **Amplify**, **CloudWatch**, **load balancers**, and related services **do**
- For each piece, know **what would break if it did not exist**
- Walk a **typical deployment procedure** as an overview of stages, not as console clicks
- Keep **secrets** out of Git, compare **PaaS** with AWS, and use a production checklist
- Internalise **do’s and don’ts** with real billing and security disasters

---
## Why a Simple Backend Deployment Will Not Work

A React page that renders on your laptop, and a FastAPI route that returns the right JSON on `http://127.0.0.1:8000`, have proved the **feature**. They have not proved that other people can use the **product**.

Beginners often try a “simple deploy” next. Those shortcuts fail for reasons that are not about JSX, FastAPI routers, or SQL queries.

- **Official Definition:** A **backend** is the process that runs on a server, applies rules, holds secrets, and answers other programs over the network (usually HTTP).
- **In Simple Words:** The kitchen. The browser is the dining table. Guests should not walk into the kitchen and read the safe’s PIN.
- **Real-Life Example:** The IRCTC site you see is the counter. The computer that checks seats and passwords is the backend.

Here is what “simple” usually means, and why it breaks.

### It works only on localhost

- **Official Definition:** **Localhost** (often `127.0.0.1`) means “this same computer.” Other machines on the internet cannot open your app at that address.
- **In Simple Words:** A doorbell that only rings inside your room.
- **Real-Life Example:** Your hostel Wi-Fi printer prints for you. A relative in another city cannot send it a page.

**Need:** Faculty and teammates will not install Python, FastAPI, and a SQL engine on their laptops to try your API. They will not run `npm start` for your React app either.
**Common doubt:** *"If React and FastAPI work on my laptop, is the product deployed?"* No. Local success answers “does the feature work?” Deployed success answers “can others reach it when my lid is shut?”

![Localhost React FastAPI and SQL stay on one machine while a faculty phone cannot reach them, versus a public HTTPS path to FastAPI and SQL](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc4/sessionmc4-01-localhost-vs-public-path.png)

### You leave FastAPI running on a home or hostel PC

You can “open a port” on a personal computer and share an IP. That is not a product.

- The **IP address** of a hostel or home connection often **changes**. Yesterday’s link dies.
- Many ISPs **block** incoming traffic. Friends get connection timed out.
- When the laptop **sleeps**, the process dies.
- There is usually **no HTTPS** certificate. Browsers warn; some APIs refuse.
- There is **no identity system**. Anyone who finds the port can hit it. There is no clean way to say “this process may read the database, that intern may not delete the disk.”
- There are **no serious logs or alarms**. When it breaks at 2 a.m., you find out from a WhatsApp “bhai, down hai.”

### You copy the project folder to a friend’s computer

The friend’s **Python version**, virtualenv, and React `node_modules` differ. “Works on my machine” appears again.

Secrets in a `.env` file travel on a pen drive. You now have **two** unofficial copies of a **SQL** password.

### You upload files to a cheap shared host with FTP

That can publish a **static** HTML/CSS page. **FastAPI** needs a **long-running process** (uvicorn or similar), a **port**, **environment variables**, a **SQL** connection that is not “the file on my Desktop,” and a way to **restart** after a crash. A folder of files on a web host is not that process.

**Logic:** A product deploy has to solve **reachability**, **process lifetime**, **HTTPS**, **secrets**, **identity**, **the database**, **logs**, and **a bill you can see**. A laptop and a USB cable solve none of those as a system.

### Your SQL database is still on the laptop

React calling FastAPI is only half the chain. FastAPI calling **SQLite on disk** or **Postgres on localhost** is the other half. If you “deploy” only the API and leave the database on your machine, every query fails the moment the laptop is closed.

### Activity: Name the Failure

A student shares `http://192.168.1.8:8000` (local FastAPI) from hostel Wi-Fi. A faculty member in another city cannot open it. Pick the main reason: (a) the FastAPI route is wrong, (b) the address is a **private LAN** address, not a public internet address, (c) AWS is not installed on the faculty laptop.

**Answer: (b).** Private addresses such as `192.168.x.x` never reach the public internet.

---
## What Deployment Means

Once you accept that the laptop cannot be the shop, you need a precise word for the move.

- **Official Definition:** **Deployment** is placing an application on a host that other people or programs can reach through a stable network address, with a process that the host (not your laptop lid) keeps running.
- **In Simple Words:** The app gets a public door, a process that stays up, and a place for keys that is not a chat screenshot.
- **Real-Life Example:** Practising a canteen billing app alone vs giving the floor a link that works when your laptop is closed.

| Topic | On your laptop | After a real deploy |
|---|---|---|
| Who starts the process | You, in a terminal | The host starts and restarts it |
| URL | `http://127.0.0.1:8000` (FastAPI) or `http://localhost:5173` (React) | `https://…` that a phone on mobile data can open |
| When it stops | Sleep, closed lid, ended terminal | Host policy (or a crash you can see in logs) |
| Secrets | Local `.env` (must stay off Git) | Host dashboard or a secret store |
| Who can call it | Mostly you | Anyone you allow on the internet (or a locked network) |

Deployment does **not** make wrong logic correct. It changes **who can knock**, **who owns uptime**, and **where keys live**.

That host used to be a metal box you bought and parked in a room. Today the usual host is rented from a **cloud**.

---
## What Cloud Computing Is

You do not need to buy a rack of computers to put an API on the internet. You rent time, disk, and network from a company that already built the buildings.

- **Official Definition:** **Cloud computing** is on-demand use of remote **compute**, **storage**, and **networking**, billed by what you use, instead of buying and running every server yourself.
- **In Simple Words:** You hire machines in someone else’s locked building, by the hour or by the request, instead of parking a PC under your bed.
- **Real-Life Example:** Taking an Ola when you need a ride, instead of buying a car for a two-day trip.

Three facts stay true in every cloud:

- Your **code** is still your code. The cloud does not magically fix a leaked key.
- Your **laptop sleep** no longer stops the process. The provider’s machines own uptime.
- Your **bill** is a **meter**. A forgotten machine keeps charging, the same way a cab left waiting still runs the meter.

- **Official Definition:** The **shared responsibility model** says the cloud provider secures the **infrastructure** (buildings, hardware, core network). You secure **what you put in**: accounts, data, application config, and access rules.
- **In Simple Words:** The mall has outer-gate security. You still lock **your** stall and you do not tape the PIN on the shutter.
- **Real-Life Example:** A hostel warden guards the campus gate. A stolen locker PIN is still your problem.

**Common doubt:** *"If it is in the cloud, Amazon is responsible if my data leaks."* Only for their buildings and hypervisor. An open bucket, a root key on GitHub, or a public SSH port is **your** side of the model.

Cloud is the **idea**. The companies that sell it are **brands**.

---
## Cloud Is an Idea. AWS Is a Brand

**Amazon Web Services (AWS)** is one vendor’s catalogue. It is not the definition of the cloud. Microsoft **Azure**, Google **Cloud Platform (GCP)**, and others sell the same *kind* of rental: computers, disks, networks, identity, logs.

- **Official Definition:** A **cloud provider** (or hyperscaler) is a company that offers cloud computing services to many customers over the internet, on shared physical infrastructure that is isolated by software.
- **In Simple Words:** A brand of rented computer rooms. AWS is Amazon’s brand. Azure is Microsoft’s. GCP is Google’s.
- **Real-Life Example:** UPI is the idea of a real-time payment rail. PhonePe, GPay, and BHIM are **apps/brands** on that idea. You can understand UPI without marrying one app.

| Job you need | Typical AWS name | Typical Azure name | Typical GCP name |
|---|---|---|---|
| Virtual computer | **EC2** | Virtual Machines | Compute Engine |
| Object files | **S3** | Blob Storage | Cloud Storage |
| Identity and permissions | **IAM** | Azure AD / Entra ID + RBAC | IAM |
| Container image store | **ECR** | Container Registry | Artifact Registry |
| Run containers | **ECS / Fargate / App Runner** | Container Apps / AKS | Cloud Run / GKE |
| Logs and alarms | **CloudWatch** | Monitor | Cloud Logging / Monitoring |
| HTTP traffic split | **Elastic Load Balancing** | Load Balancer | Cloud Load Balancing |
| Git-to-website frontend | **Amplify Hosting** | Static Web Apps / App Service | Firebase Hosting / Cloud Run |

![Same cloud jobs under three brands — AWS, Azure, and GCP names for compute, object files, IAM, container registry, and logs](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc4/sessionmc4-02-cloud-brands-same-jobs.png)

**Need:** Job descriptions say “AWS” most often in this industry slice, so this lesson uses AWS names. The **jobs** transfer. An Azure VM is still “a rented computer.”
**Logic:** If you only memorise the letters **EC2** without the job “rented computer,” you cannot move to another brand. If you learn the job, the next brand is a dictionary lookup.
**Common doubt:** *"Do I have to learn all three clouds now?"* No. Learn **one** catalogue in depth (AWS here). Keep the table above so you are not shocked when a teammate says “Blob Storage.”

Other names you will hear: **Oracle Cloud**, **IBM Cloud**, and smaller VPS shops. Render and Railway are **not** full clouds in the AWS sense.

They are **PaaS** products that sit *on* someone’s computers and hide most of the catalogue. You will compare them after you have the AWS map.

This lesson now stays with **AWS** — as the brand whose names you must be fluent in.

---
## How an AWS Account Is Organised

You do not “turn on AWS” as one app. You open an **account**, pick a **region**, then switch on **named services**.

- **Official Definition:** An **AWS account** is the billing and isolation boundary for resources. Resources in one account are not automatically visible to another account.
- **In Simple Words:** One customer number. One bill. One root owner.
- **Real-Life Example:** One PAN-linked bank account for a shop. Another shop’s lockers are not yours.

- **Official Definition:** An AWS **Region** is a geographic cluster of data centres. You choose one when you create most resources.
- **In Simple Words:** You pick the city whose computer rooms will host this app.
- **Real-Life Example:** For users in India, **Mumbai** (`ap-south-1`) or **Hyderabad** (`ap-south-2`) is a nearer counter than Virginia (`us-east-1`).

- **Official Definition:** An **Availability Zone (AZ)** is an isolated location *inside* a region — separate building, power, and network — so one failure is less likely to take the whole region.
- **In Simple Words:** Different buildings in the same city campus.
- **Real-Life Example:** Two exam halls in the same college. A fan failure in Hall A should not darken Hall B.

**Need:** Creating the same computer in Mumbai **and** Ohio looks like “backup.” It is often a **double bill** and a confused map.
**Logic:** Beginners pick **one** region near users. Copies across regions are a later, deliberate choice.
**Common doubt:** *"Is AWS one giant computer in America?"* No. It is many regions. **Your** resources live where **you** created them.

Before you rent a computer, you need a rule for **who is allowed to rent it**. That system is **IAM**. Skipping it is how accounts get stolen.

---
## IAM: Users, Roles, Policies, and Why They Exist

Every click in AWS is done **as an identity**. If that identity is the account owner, a leak is a total loss. **IAM** exists so daily work uses **named, limited** identities.

- **Official Definition:** **IAM** (Identity and Access Management) is the AWS service that controls **who** (user, role, or application) can do **what** on **which** resource, under which conditions.
- **In Simple Words:** Name tags and door permissions. The app should not use the building owner’s master key.
- **Real-Life Example:** A college library card can borrow books. It cannot open the accounts-office safe.

![IAM decision path — identity, policy, action, resource, then Allow or Deny — machines wear roles not root](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc4/sessionmc4-03-iam-allow-deny-flow.png)

### Root user

- **Official Definition:** The **root user** is the email-and-password identity that created the AWS account. It has full, unrestricted power over that account.
- **In Simple Words:** The building owner. Not the intern. Not the FastAPI process.
- **Real-Life Example:** The principal’s master keys. Staff get labelled keys. The principal’s bunch is not issued to the canteen.

**Need:** Root can close the account, change billing, and delete everything.
**Logic:** Enable **MFA** on root, store those credentials offline, and **stop using root for labs**.
**Common doubt:** *"Can I just use the root email for everything? It is only me."* You are one leaked password away from miners launching machines in **your** name. Solo beginners still make an IAM user for daily work.

### IAM user

- **Official Definition:** An **IAM user** is a named identity in the account, usually a person, with its own password (for the console) and optional **access keys** (for programs).
- **In Simple Words:** A staff ID card with a name on it.
- **Real-Life Example:** “Priya – lab student” can start a small computer. She cannot create another account or turn off billing alarms.

### IAM group

- **Official Definition:** An **IAM group** is a collection of IAM users that share the same permission set.
- **In Simple Words:** A batch. Put the student in “Lab-Batch” instead of ticking twenty boxes per person.
- **Real-Life Example:** All TAs get the “TA” door set. You do not engrave doors person by person.

### IAM policy

- **Official Definition:** An **IAM policy** is a JSON document that states **Allow** or **Deny** for actions (such as `s3:GetObject`) on resources (such as one bucket).
- **In Simple Words:** The written rule glued to the ID card: “may read this locker, may not delete the building.”
- **Real-Life Example:** A visitor pass that says “library only, till 5 p.m.”

### IAM role

- **Official Definition:** An **IAM role** is an identity **assumed** by a person, a service, or an application for a time, without long-lived passwords baked into the app. Permissions are attached to the role, not pasted as keys inside a FastAPI file.
- **In Simple Words:** A job lanyard you wear while on duty. The EC2 machine **wears** “can-read-photos-bucket.” You do not tattoo the master PIN on the machine.
- **Real-Life Example:** The invigilator room issues a hall-duty badge for three hours. When duty ends, the badge is returned. The person is not the badge.

**Need:** Applications must talk to S3 or Secrets Manager. If you paste **access keys** into the project, GitHub sees them, and the internet can spend on your card.
**Logic:** Prefer a **role** on the compute (EC2 instance profile, ECS task role). The platform hands short-lived credentials. Nothing secret sits in the repo.
**Common doubt:** *"User and role look the same."* A **user** is usually a human with a password. A **role** is a hat a machine or a human **puts on**. Machines should wear **roles**.

### Access keys

- **Official Definition:** An **access key** is a long-lived key pair (`AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`) that a program uses to sign AWS API calls as an IAM user.
- **In Simple Words:** A password for programs, not for typing in the website login box.
- **Real-Life Example:** An ATM PIN that never expires until you revoke it. If the slip is photocopied, the copy still works.

**Least privilege:** grant only the actions the job needs, on only the resources it needs. “AdministratorAccess for convenience” is how a stolen intern key empties the account.

### If IAM did not exist

- Every script would use the **root** password.
- You could not say “this machine may read one bucket.”
- You could not fire a contractor without changing the one shared password.
- A single GitHub leak would be a **full** account takeover by design.

IAM is not bureaucracy. It is the difference between a labelled staff door and a master key under the plant pot.

### Activity: Match the Identity

Match: (1) email that opened the account, (2) Priya logging into the console for a lab, (3) the JSON that says `s3:GetObject` on one bucket, (4) the hat an EC2 machine wears to read that bucket. To: root / IAM user / policy / role.

**Answers:** 1 → root, 2 → IAM user, 3 → policy, 4 → role.

---
## The AWS Catalogue You Must Be Fluent In

IAM answers **who**. The rest of the catalogue answers **where the process runs**, **where files live**, **how traffic arrives**, and **how you notice failure**. For each service below you will see **what it does** and **what the world looks like if it is missing**.

### EC2 — a rented computer

- **Official Definition:** **Amazon EC2** (Elastic Compute Cloud) provides **virtual machines** (instances) you choose, start, stop, and whose operating system you are responsible for.
- **In Simple Words:** A Linux (or Windows) PC in AWS’s building. You pick the size. You are the sweep-the-shop owner.
- **Real-Life Example:** Renting a lockable shop. Electricity is included. Cleaning, locks, and what you sell are yours.

**What it does:** runs your backend process (`uvicorn` / FastAPI or similar) 24×7, with a public or private address, until you **stop** or **terminate** it.

**If EC2 (and other compute) did not exist:** you would ship physical servers, wait weeks, and still own power and hardware failure. There would be no “start a computer in Mumbai in minutes.”

**Need:** Something has to execute the backend. S3 will not run your API.
**Logic:** EC2 is the most **raw** compute. You manage patches, SSH, and crash restart unless you put a process manager on it.
**Common doubt:** *"Is EC2 the only way to deploy?"* No. Containers and Amplify exist so you do not live on SSH. EC2 is the piece you must **understand**, even when a later lab uses a managed runner.
**Billing trap:** a running instance is billed for **hours it exists**, not hours someone used the API. Idle is not free. **Stop** (pause, disk usually remains) is different from **terminate** (the instance is deleted).

![EC2 lifecycle — launch, running billed even idle, stop versus terminate](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc4/sessionmc4-04-ec2-lifecycle-billing.png)

### S3 — a locker for objects, not a server

- **Official Definition:** **Amazon S3** (Simple Storage Service) stores **objects** (files) in **buckets**, with their own permissions and URLs.
- **In Simple Words:** A numbered locker for photos, PDFs, images, backups. It is not your FastAPI app.
- **Real-Life Example:** A steel almirah of ID photos. The clerk at the gate is compute. The almirah is S3.

**What it does:** durable file storage; optional static website hosting; origin for images and downloads.

**If S3 did not exist:** files would sit on an EC2 disk. When that instance is **terminated**, the photos can die with it. Sharing a file would mean copying it machine to machine.

**Common doubt:** *"I uploaded a file, so my API is deployed."* No. Upload is storage. An API is a **running process**.

### ECR — a shelf for sealed app boxes

- **Official Definition:** **Amazon ECR** (Elastic Container Registry) is a private store for **container images** in your account and region.
- **In Simple Words:** A warehouse shelf of sealed boxes. Each box is a snapshot of the app plus the files it needs to run.
- **Real-Life Example:** Exam-cell packets on a numbered shelf. Invigilators fetch a packet. They do not rewrite the paper in the corridor.

**What it does:** holds versioned images so any runner (ECS, App Runner, even another cloud later) pulls the **same** box.

**If ECR did not exist:** you would copy folders over SSH, hope Python and library versions match, and never know which “copy” is production.

You do not need to master Docker in this lesson. You need the **job**: a **recipe** becomes an **image**, the image sits in a **registry**, a **runner** starts a **container** from it.

### ECS, Fargate, and App Runner — staff who run the box

- **Official Definition:** **Amazon ECS** (Elastic Container Service) runs containers from images. **Fargate** is a launch type where AWS manages the machines under those containers. **AWS App Runner** is a managed service that pulls an image (or a repo) and exposes an HTTPS service with fewer knobs than raw ECS.
- **In Simple Words:** ECS is the roster of running boxes. Fargate means you do not hire a separate EC2 janitor. App Runner is the closest AWS cousin to “here is a box, give me a URL.”
- **Real-Life Example:** A managed food-court stall vs running the whole kitchen yourself on EC2.

**What they do:** keep the desired number of containers running, restart crashes, attach IAM **roles**, inject environment variables.

**If they did not exist:** every team would SSH into EC2, run uvicorn by hand, and invent their own restart scripts. That is how 3 a.m. “who restarted FastAPI?” begins.

![FastAPI package to sealed image to ECR in Mumbai to App Runner or ECS Fargate, with secrets injected at start](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc4/sessionmc4-05-image-ecr-run.png)

### Amplify — Git to a frontend URL

- **Official Definition:** **AWS Amplify** (especially **Amplify Hosting**) connects a Git repository for a web app, builds it, and serves it on HTTPS. It can also add helper libraries for auth and APIs; hosting is the piece this lesson requires you to name.
- **In Simple Words:** Push the React/Vite frontend to Git. Amplify builds and publishes a public site. It is not a replacement for a serious backend process, though it can talk to one.
- **Real-Life Example:** The printed menu board and shop-front painting. The kitchen (API) is still EC2/ECS.

**What it does:** frontend CI/CD, HTTPS, preview branches, a URL faculty can open.

**If Amplify (or any static host) did not exist:** you would copy `dist/` onto an EC2 nginx folder by hand, forget to rebuild, and mix frontend files with backend secrets on one machine.

**Common doubt:** *"Can I put my FastAPI app on Amplify and be done?"* Amplify Hosting shines for **web frontends** (HTML/CSS/JS/React). A long-running FastAPI process still belongs on **compute** (EC2, App Runner, ECS). Do not mash UI and API into one confused bucket.

![Amplify Hosting — Git React HTML CSS JS to build to HTTPS frontend, which calls FastAPI on compute not localhost](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc4/sessionmc4-06-amplify-git-to-url.png)

### Elastic Load Balancing — the front door that spreads work

- **Official Definition:** **Elastic Load Balancing (ELB)** distributes incoming traffic across multiple targets (EC2 instances, containers). The common HTTP/HTTPS flavour is the **Application Load Balancer (ALB)**.
- **In Simple Words:** One public address. Many workers behind it. If one worker fails a **health check**, traffic stops going there.
- **Real-Life Example:** Several ticket windows, one queue signboard. A closed window stops getting people. The queue does not vanish.

**What it does:** HTTPS termination, path-based routing, health checks, hiding private instances from the raw internet.

**If load balancers did not exist:** users would bookmark one EC2 public IP. That machine’s reboot is a full outage. You could not take one instance down for an update without taking the app down.

**Billing trap:** an ALB has an **hourly** charge even when nobody is using the app. Forgotten load balancers are a classic student bill.

### Auto Scaling — add or remove computers from a rule

- **Official Definition:** **Amazon EC2 Auto Scaling** (and similar scaling for ECS) changes the number of running instances or tasks from rules you set (CPU, request count, or a schedule).
- **In Simple Words:** If the queue is long, open another window. If the campus is empty at night, close windows.
- **Real-Life Example:** Extra IRCTC capacity around festival TATKAL hours, then back down.

**If it did not exist:** you would either pay for peak size all month or watch the app die on launch day.

Beginners often skip Auto Scaling on the first API. You still must **know the job**, so “we will just pick a huge EC2” is not your only idea.

### CloudWatch — logs, metrics, alarms

- **Official Definition:** **Amazon CloudWatch** collects **metrics**, **logs**, and **alarms** for AWS resources and for what your process prints.
- **In Simple Words:** The notebook of “what the server said” plus a bell when errors or spend cross a line.
- **Real-Life Example:** CCTV plus a buzzer when the fridge door stays open.

**What it does:** FastAPI / Python logs (and the frontend build log) can land in a **log group**; CPU graphs sit next to them; an alarm can email/SMS you.

**If CloudWatch did not exist:** you would SSH into machines to `grep` files, miss crashes after a restart, and notice the bill only when the bank SMS arrives.

**Need:** Deployment without observability is a shop with no accounts book.
**Common doubt:** *"I will watch the terminal."* Your terminal is not attached after you close the laptop. CloudWatch is.

### VPC and security groups — the compound wall

- **Official Definition:** A **VPC** (Virtual Private Cloud) is a logically isolated network you define inside a region. A **security group** is a virtual firewall on an instance or load balancer: allow/deny by port and source.
- **In Simple Words:** Campus roads (VPC) and each building’s door list (security group).
- **Real-Life Example:** Main gate plus “lab 3 allows only staff IDs on port 22.”

**What they do:** keep databases and EC2 on **private** subnets; expose only the load balancer; refuse SSH from the whole internet.

**If they did not exist:** every machine would be on a flat public network. Port 22 open to `0.0.0.0/0` would be the default disaster.

**Common error:** “Allow all traffic from anywhere” to “just test.” That test stays up. Bots find SSH in minutes.

### Route 53 — names, not numbers

- **Official Definition:** **Amazon Route 53** is AWS’s **DNS** service: it maps human names (`api.collegeapp.in`) to load balancers or other targets.
- **In Simple Words:** The directory that turns a name into the current door.
- **Real-Life Example:** Contacts in your phone. You do not memorise every new number when someone changes SIM.

**If DNS did not exist:** you would share raw IPs, and every time AWS gave the load balancer a new address, every client would break.

### CloudFront — a cache at the edge (brief)

- **Official Definition:** **Amazon CloudFront** is a **CDN**: it caches copies of content at locations closer to users.
- **In Simple Words:** Photocopy the menu to many stalls so Mumbai users do not fetch every image from a Virginia disk.
- **If it did not exist:** every image hit would travel to your origin. Slow pages, higher **data-transfer** bills.

You do not need CloudFront on a first API. You need to recognise the **job** when a tutorial adds it.

### RDS — a managed database (brief)

- **Official Definition:** **Amazon RDS** runs managed database engines (PostgreSQL, MySQL, and others) with backups and patching handled more than on a raw EC2.
- **In Simple Words:** A dedicated SQL server in the cloud, not SQLite on your laptop and not Postgres installed “next to” FastAPI on the same box.
- **If it did not exist:** people copy the local SQLite file onto EC2, or install Postgres **on the same instance** as FastAPI. Disk full or terminate instance → tables gone.

You already write **SQL**. Local SQL is not deployed SQL.

A first demo can skip RDS. A real product should not keep the source of truth on the API box or on a hostel laptop.

### Secrets Manager and SSM Parameter Store

- **Official Definition:** **AWS Secrets Manager** stores credentials encrypted at rest and hands them to identities that IAM allows. **SSM Parameter Store** holds config and optional **SecureString** values.
- **In Simple Words:** A cash locker (Secrets Manager) and a labelled stationery cupboard (Parameter Store). Both still use IAM as the staff-ID rule.
- **If they did not exist:** passwords would live in `.env` files copied onto EC2, then into Git “for five minutes.”

### Lambda — code without a rented PC (brief)

- **Official Definition:** **AWS Lambda** runs a function in response to an event. You do not patch an OS. You pay per invocation (with a free monthly cap on many accounts).
- **In Simple Words:** A clerk who appears for one stamp, then disappears. Not a shop that stays open all night.
- **Common doubt:** *"Is Lambda the same as my always-on API?"* Only if you design it that way (plus an API Gateway). This lesson’s default mental model for a student API is still a **long-running process** on EC2/App Runner/ECS.

### Activity: If This Service Vanished

On paper, write one sentence each: what breaks if (1) IAM, (2) S3, (3) the load balancer, (4) CloudWatch disappear from a running product.

**Sample:** (1) everyone shares root; a leak is total. (2) files live on one disk and die with the instance. (3) one IP, one machine, full outage on reboot. (4) you only learn about failure from users, and you never see a silent bill.

---
## How a Typical Request Travels

Names are easier when you see them in **order**. A user on a phone does not “hit EC2.” A chain runs.

1. The phone asks **DNS** (often Route 53) for `api.myapp.in`
2. DNS points at a **load balancer**
3. The load balancer **health-checks** targets and forwards HTTPS to a healthy **EC2** instance or **ECS** task
4. The process reads a **secret** (role + Secrets Manager), maybe reads **S3** or **RDS**
5. **CloudWatch** keeps the log line and the CPU point
6. **IAM** decided every one of those “may I?” questions

The frontend the human sees may be on **Amplify**. The browser then calls the API URL. Two deploys, one product.

![Request path — phone to Route 53 to ALB to FastAPI on EC2 or ECS to RDS and S3, with CloudWatch logs and IAM on each hop](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc4/sessionmc4-07-request-path.png)

Keep this chain. Tutorials that start on a random screen make sense once the chain is in your head.

---
## Typical Deployment Procedure

This is the **overview of stages**, not a click-path. You should be able to tell the story without the console. Practice later fills the buttons.

![Typical deploy stages — lock account, name jobs, package FastAPI, ECR, run with IAM role, load balancer and DNS, Amplify, CloudWatch and bill](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc4/sessionmc4-08-deploy-stages.png)

### Stage 0 — Lock the account before any app

- Create / confirm the AWS account
- Enable **MFA** on **root**; do not use root for daily work
- Create an **IAM user** (or SSO) for yourself with limited rights
- Set a **billing alarm** and look at **Billing** once
- Pick **one region** (Mumbai or Hyderabad for India-first users)

If you skip Stage 0, every later stage can become a disaster with a working app.

### Stage 1 — Name what you are deploying

- **Frontend** (HTML/CSS/JS/React) vs **backend** (FastAPI process) vs **database** (SQL) vs **files** (images, PDFs)
- They are **different jobs**. Amplify / S3 / EC2-or-container / RDS are not interchangeable.

### Stage 2 — Package the backend so it is not “a folder on my laptop”

- FastAPI listens on a port the platform will assign (often `PORT`)
- It exposes a **health** route that returns ok and prints **no** secrets
- Dependencies are listed (`requirements.txt` or a lockfile), not “whatever was in my venv”
- Secrets are **not** in the package; they are names such as `os.environ["DATABASE_URL"]`

A **container image** is the usual sealed package. The **idea** is portability: same box on a laptop runner, on PaaS, or on ECS. This lesson does not walk Dockerfile syntax.

### Stage 3 — Put the sealed box on a shelf in your region

- Push the image to **ECR** in the **same region** you will run
- Tag it so you can **roll back** (yesterday’s image still exists)

### Stage 4 — Run the box

- **App Runner** or **ECS on Fargate** for “please run this image”
- **EC2** only when you *choose* to own the OS
- Attach an **IAM role** (not pasted access keys)
- Inject env vars and secrets at **start time**

### Stage 5 — Put a front door on it

- **Load balancer** + HTTPS for an API that must survive one instance dying
- **Route 53** name so nobody bookmarks a raw IP
- Security groups: public HTTPS on the door; SSH (if any) not to the world

### Stage 6 — Publish the frontend separately

- **Amplify Hosting** from Git for the UI
- The UI’s config points at the **API URL**, not at `localhost`

### Stage 7 — Watch and pay on purpose

- **CloudWatch** logs open in a tab you can find
- Alarm on errors and on **estimated charges**
- Know how to point traffic at the **previous** image (rollback)

That is a complete deploy **story**. Clicks differ by year and by service. The stages do not.

### Activity: Order the Stages

Shuffle on paper: (A) billing alarm and CloudWatch, (B) IAM user + MFA on root, (C) run the image with a role, (D) decide frontend vs API, (E) health route and no secrets in the package, (F) load balancer + DNS name.

**Answer:** B → D → E → C → F → A. Account lock is first. Watch-and-pay is last only as a *stage number*; the **alarm** itself is created in Stage 0 and checked again at the end.

---
## Environment Variables and Secrets

Config and secrets look similar in FastAPI: both are often `os.environ["SOMETHING"]`. They are not the same in **risk**.

- **Official Definition:** An **environment variable** is a key–value pair provided to a process by its operating environment, not hard-coded in source.
- **In Simple Words:** A sticky note on the box: `PORT=8000`, `ENVIRONMENT=production`.
- **Real-Life Example:** The canteen board says “counter 3.” That is config. The locker PIN is a **secret**.

- **Official Definition:** A **secret** is a credential or private value — API key, **SQL** password, access token — that must not appear in source control, screenshots, lecture notes, or client-side JavaScript (your React bundle).
- **In Simple Words:** The PIN. Not the board that says “counter 3.”
- **Real-Life Example:** Your UPI PIN is a secret. The UPI app name on the home screen is not.

**Need:** Git history is forever. A key committed “for five minutes” is still in the history after you delete the line.
**Logic:** Code names the **keys**. The **values** arrive from a local `.env` (never committed), a PaaS dashboard, or Secrets Manager / SSM, under IAM.
**Common doubt:** *"If the file is called `.env`, Git ignores it automatically."* Only if `.gitignore` lists `.env`. Always check.

Keep secrets off Git with a starter ignore file like this:

```text
# .gitignore — complete starter for a React frontend + FastAPI backend folder
node_modules/   # React install output; restore with npm/yarn
venv/           # Python virtualenv; restore from requirements.txt
.venv/          # Alternate venv folder name
__pycache__/    # Python bytecode; not source
.env            # Local secrets; never commit
.DS_Store       # Laptop junk file
```

**How this file works**

- `node_modules/` is the React install tree; Git holds `package.json`, not the install
- `venv/` / `.venv/` and `__pycache__/` are Python environment noise; Git holds `requirements.txt`, not the venv
- `.env` is the local values file; Git holds key **names** in FastAPI/React code, not values

On AWS, you do **not** bake `.env` into an image. You store the value in **Secrets Manager** (or a SecureString), grant the **task / instance role** permission to read **that one** secret, and inject it when the process starts.

If a real key ever lands in Git:

1. **Rotate** the key at the provider (treat the old one as public)
2. Remove it from the repo; history may still contain it — rotate first
3. Check CloudWatch, GitHub, and chat screenshots for copies
4. Confirm `.gitignore` before the next commit

Deleting one line in a new commit is **not** enough.

**Common error:** Putting `AWS_ACCESS_KEY_ID` or a SQL password in the **React** bundle. Anything shipped to the browser is public.
**Common error:** Logging `os.environ` in production. Logs are copied into CloudWatch. Secrets then sit in the log group.

### Activity: Find the Leak

Which belongs in Git? (a) `PORT=8000` documented in README as a default, (b) a real database password in `.env` committed “just this once”, (c) `os.environ["DATABASE_URL"]` in FastAPI code.

**Answer:** (a) and (c) are acceptable patterns. **(b) is a leak.** Rotate; deleting the line is not enough.

---
## PaaS (Render / Railway) vs AWS

**PaaS** means the host hides most of the building. You connect a Git repo, set env vars in a dashboard, and receive a URL. **Render** and **Railway** are PaaS products many student projects use first.

AWS can **behave** like PaaS (**App Runner**, **Amplify**) or like a box of parts (**EC2**, VPC, load balancers). The tradeoff is **speed to first URL** versus **number of knobs**.

- **Official Definition:** A **Platform as a Service (PaaS)** host runs your application and manages servers, operating system patches, and often HTTPS, while you supply code (or an image) and configuration.
- **In Simple Words:** You bring the menu and the cash-drawer rules. They bring the stall, electricity, and the lock at night.
- **Real-Life Example:** A managed food court versus a roadside stall you brick yourself.

| Question | Render / Railway (typical PaaS) | AWS (this lesson’s map) |
|---|---|---|
| First public URL | Often fastest from Git | Account, IAM, region first |
| What you manage | App, env vars, sometimes a container | App, IAM, region, alarms; more if you pick EC2 |
| Secrets | Dashboard env vars | Dashboard or Secrets Manager + IAM |
| Bill shape | One product plan or usage | Many meters: compute, storage, transfer, idle ALB |
| When it hurts | Sleep on free plans; less control | Easy to over-build and over-spend |
| When it shines | Course pilots, Friday demos | AWS-specific services, IAM practice, job fluency |

**Need:** Students jump to EC2 because a blog said “real engineers use AWS,” then spend the week on SSH instead of the FastAPI routes they already wrote.
**Logic:** Choose the **smallest host that meets the checklist**. A Render URL that stays up and keeps secrets out of Git is a better early project than a half-secured EC2.
**Common doubt:** *"Will companies laugh if my project is on Render?"* Companies care that you can explain **deploy, IAM, secrets, logs, rollback, and bills**. AWS on a résumé helps when you used it **on purpose**.

Stay on **PaaS** when you need a demo this week and one service.
Move toward **AWS** when you must use S3/IAM/ECR, or when you are practising this map.

### Activity: Pick the Host

Team A: FastAPI + SQL, one key, faculty demo on Friday. Team B: lecture images in S3 and an IAM lab.

**Answers:** A → PaaS (or App Runner if the image is already the unit). B → AWS.

---
## Free Tier Is a Starter Plate, Not a Gift

AWS does not mean “no bill.” **Free Tier** is a **capped allowance**. It expires or overruns. Extra usage is charged.

- **Official Definition:** **AWS Free Tier** is a set of usage allowances on selected services for eligible accounts — some always-free within monthly caps, some time-limited after signup, plus occasional credits or trials. Exact offers **change**; you must read the current page for **your** account type.
- **In Simple Words:** A trial thali. Extra bowls are billed.
- **Real-Life Example:** A new UPI app may give ₹100 cashback. Sending ₹10,000 still uses real money.

**Always-free** caps still have monthly limits. **12-month** style offers end. New accounts may receive **credits** instead of classic hours. Do not memorise last year’s GB table. **Read the current page** and **watch the alarm**.

Typical overruns that have nothing to do with “being advanced”:

- A second region “just to try”
- EC2 left **running** during vacation
- **Data transfer out** (people downloading from S3)
- A public bucket treated as a free CDN by the internet
- **NAT Gateway** or **load balancer** from a half-finished tutorial
- GPU / large instance types launched by a leaked key (miners)

---
## Do’s, Don’ts, and Real Disasters

These are not scare stories for decoration. Each one maps to a control you now have a **name** for.

### Do

- Turn on **MFA** for root and for your IAM user
- Use an **IAM user/role** for daily work; lock root away
- Set a **billing alarm** the day the account exists (a small amount, not “I’ll notice”)
- Prefer **one region**
- Prefer **roles** on compute instead of long-lived access keys in files
- Put `.env` in **`.gitignore`**; never commit secrets
- **Stop** or **terminate** what you are not studying this week
- Open **only** the ports you need; SSH never from `0.0.0.0/0`
- Keep S3 private unless the object is *meant* to be public
- Confirm you can find **CloudWatch** logs for the process
- Know **stop vs terminate**, and that **idle still bills**

### Don’t

- Daily-drive the **root** account
- Paste **AdministratorAccess** on a student user “so things work”
- Leave EC2 **running** when nobody is using it — the meter does not care
- Forget load balancers, NAT gateways, and unattached resources
- Commit `AWS_SECRET_ACCESS_KEY` “temporarily”
- Make a bucket public to “test the image URL”
- Log full env vars
- Assume Free Tier = cannot be charged
- Follow a blog’s “open all traffic” screenshot

### Disaster: idle compute and leftover doors

A running **EC2** instance is billed for **on-time**, not for useful requests. Students leave a lab instance on through a break. The API was hit by nobody — the bill still arrives.

Load balancers and NAT gateways charge **hourly** even at near-zero traffic. A tutorial that “will be deleted tomorrow” becomes a silent standing order.

**Control you now can name:** stop/terminate, one region, billing alarm, delete the ALB you are not using.

### Disaster: leaked access keys and crypto mining

Public GitHub commits that contain AWS keys are scraped **within minutes**. Attackers launch the most expensive instances they can (often GPU) in **your** account for cryptocurrency mining.

Public write-ups over many years show surprise bills from thousands to tens of thousands of dollars. AWS sometimes offers **abuse credits**, not as a right.

**Control you now can name:** no long-lived keys in Git, IAM least privilege, CloudWatch/billing alarm, rotate immediately, prefer **roles**.

### Disaster: Code Spaces, 2014

The hosting company **Code Spaces** had its AWS console compromised. Attackers tried extortion, then **deleted** EC2, S3, and machine images. The company publicly stated it could not recover and **shut down**.

The lesson is not “use a smaller cloud.” The lesson is **IAM + MFA + not living as root**, plus backups that an attacker with console admin cannot wipe in one shot.

**Control you now can name:** root MFA, separate admin from daily user, backups with separate control, CloudWatch/CloudTrail (audit log of who did what — know that the audit log **exists**).

### Disaster: Capital One, 2019

A misconfigured **WAF** plus an **over-permissive IAM role** on EC2 allowed a server-side request that stole **temporary credentials** from the instance metadata. Those credentials could list and read a large amount of **S3** data — on the order of **100 million** people’s records in public reporting. The compute was “in AWS.” The hole was **IAM scope + application config**, which is **your** side of shared responsibility.

**Control you now can name:** least-privilege roles, private resources, do not treat “it runs on EC2” as “it is safe.”

### Disaster: public S3 buckets

Years of news stories (enterprises and governments, including incidents discussed in the Indian press) follow the same pattern: a bucket ACL or policy left **public** “for testing,” containing backups, IDs, or customer files. S3 is excellent storage. It is a terrible honour system.

**Control you now can name:** Block Public Access on the account/bucket unless a specific object must be public; IAM policies; never use public-read to debug.

### Disaster: SSH open to the world

Security group `0.0.0.0/0` on port **22**. Bots brute-force. The instance becomes a miner or a pivot into S3 via an overly broad role (the Capital One *shape*, at student scale).

**Control you now can name:** security groups, no public SSH, SSM Session Manager later if you must administer, keys not passwords.

### Activity: Name the Control

For each headline, write the **service or IAM idea** that should have reduced the blast: (1) GPU miners after a GitHub push, (2) ₹ surprise after a two-week unused EC2, (3) PDF backups of IDs found on a URL with no login, (4) whole company storage deleted from the console.

**Sample:** (1) access keys + missing least privilege + no alarm, (2) idle EC2 + no billing alarm, (3) public S3, (4) root/admin without MFA and without separated backup account.

---
## A Short Production Deploy Checklist

Tick only what is **true today**.

1. **Reachability** — HTTPS opens from a phone **not** on your hostel Wi-Fi
2. **Health** — a health URL returns ok and prints no secrets
3. **Process** — the host, not your laptop lid, owns the process
4. **Config vs secret** — `PORT` is config; API keys live in a secret store or dashboard
5. **Git** — `.env` is ignored; history does not contain a real key
6. **IAM** — running identity is not root and is not AdministratorAccess
7. **Region** — one region near users
8. **Observability** — you know the CloudWatch (or PaaS) log place
9. **Rollback** — previous image or Git deploy still exists
10. **Bill** — alarm exists; unused EC2/ALB/NAT stopped or deleted
11. **Storage** — S3 is not world-writable “for convenience”
12. **Client bundle** — no AWS keys in frontend JavaScript
13. **Network** — SSH is not `0.0.0.0/0`; only the load balancer needs to be public for HTTP
14. **Root** — MFA on, not used for the deploy itself

The checklist is **host-agnostic**. Render, Railway, and AWS all have to pass the same doors. Kubernetes is **not** required for this definition of production.

### Activity: Score a Fictional Deploy

A student launched EC2 as **root**, pasted access keys in source, opened port 22 to the world, left the instance on for a month with no `/health`, and has no billing alarm.

List **five** checklist numbers that fail. **Sample:** 2, 5, 6, 10, 13 — plus 4 and 14. This is not a “strict grader.” It is an unsafe account.

---
## You Have the Map. Practice Is What Remains

You can now tell this story without a vendor video:

- A React app, FastAPI API, and SQL database on a laptop are not deployed
- Cloud is rental; **AWS is one brand**; Azure and GCP are other brands of the same jobs
- **IAM** is who-may-do-what; root is not a lifestyle
- **EC2** runs a computer; **S3** holds objects; **ECR** holds images; **ECS/Fargate/App Runner** run images; **Amplify** publishes frontends; **ALB** is the HTTP front door; **CloudWatch** is eyes and bells; **VPC/SG** are walls; **Route 53** is the name
- If any of those jobs vanished, you can say **what would break**
- A deploy is **stages** (lock account → package → registry → run → front door → watch → pay), not a single button
- Idle EC2, leaked keys, public buckets, and open SSH are not folklore. They are **meters and IAM** you already have names for

What you have **not** done in this lesson is click every console page. That is **practice**, not missing theory. When an upcoming sitting opens the console, you should recognise the rooms instead of memorising a screenshot.

---
## Key Takeaways

- **Simple deploys fail** because they do not solve public reachability, process lifetime, HTTPS, identity, secrets, logs, and a visible bill.
- **Cloud** is the rental idea. **AWS, Azure, and GCP** are brands. Learn jobs first; names are the dictionary.
- **IAM** (root, users, groups, roles, policies, keys) exists so a leak is not automatically a total loss. Machines wear **roles**.
- **EC2, S3, ECR, Amplify, load balancers, CloudWatch, VPC** each remove a specific failure mode. Idle compute and leftover ALBs still **bill**. Public buckets and Git keys are **historical disasters**, not hypotheticals.
- A typical AWS deploy is an **overview of stages**. Upcoming practice will add clicks; the stages and the fourteen-point checklist stay the skill.

---
## Important Commands, Libraries, Terminologies used

| Term | Meaning in this session | If it vanished |
|---|---|---|
| **Deployment** | App reachable; host owns the process | Only localhost rehearsals |
| **Localhost / private IP** | This machine / this LAN only | People confuse it with a public URL |
| **Cloud computing** | On-demand rented compute, storage, network | Buy and house your own servers |
| **AWS / Azure / GCP** | Brands of cloud, not the idea itself | Teams think “cloud = one logo” |
| **Account / Region / AZ** | Bill boundary / city cluster / building in that city | Surprise copies and outages |
| **Shared responsibility** | Provider: buildings. You: accounts, data, keys | “Amazon will catch my open bucket” |
| **Root user** | Unrestricted account owner | No last-resort owner — or everyone *is* owner |
| **IAM user / group** | Named person / batch of persons | Shared passwords |
| **IAM policy** | Allow/Deny rules | Permissions by rumour |
| **IAM role** | Assumed hat for a machine or session | Access keys glued into source |
| **Access keys** | Long-lived programmatic passwords | — (prefer roles; keys are a risk) |
| **Least privilege / MFA** | Minimum rights / second factor | One leak or one password = game over |
| **EC2** | Rented VM you patch | No classic “server in the cloud” |
| **S3** | Object locker | Files live and die on one disk |
| **ECR** | Image registry | Folder-copy deploys, version chaos |
| **ECS / Fargate / App Runner** | Run containers | SSH-and-pray process management |
| **Amplify Hosting** | Git-to-HTTPS frontend | Manual `dist/` copy onto a server |
| **ELB / ALB** | HTTP front door, health checks | One IP, one machine, full outage |
| **Auto Scaling** | Grow/shrink from a rule | Pay peak all month or die on launch |
| **CloudWatch** | Logs, metrics, alarms | Find out from users and bank SMS |
| **VPC / security group** | Private network / instance firewall | Everything public, SSH to the world |
| **Route 53** | DNS names | Bookmarking raw IPs |
| **CloudFront** | CDN cache | Slow, chatty origin |
| **RDS** | Managed SQL database | SQLite on the laptop / Postgres on the API box |
| **Secrets Manager / SSM** | Credential and config lockers | `.env` on disk and in Git |
| **Lambda** | Event-run function | Not required for a first always-on API |
| **Free Tier / billing alarm** | Capped starter / spend bell | Shock invoices |
| **PaaS (Render, Railway)** | Host hides the catalogue | — (valid for early demos) |
| **`.gitignore` / `.env`** | Keep values off Git / local values file | Keys in history forever |
