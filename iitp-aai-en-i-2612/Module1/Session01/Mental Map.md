```mermaid
flowchart TB
  %% Mental model: first academic session of IITP-AAI-EN-I-2612

  subgraph FOUNDATION["Foundation"]
    direction TB
    ORIENT["Previous module<br/><b>Program Orientation</b><br/>(Course map, expectations)"]
    CURR["Current Module Until Previous Session<br/><b>Python Programming and Developer Skills</b><br/>(No coding session yet — this is the start)"]
  end

  subgraph LIVE["This lecture"]
    direction TB
    CURRSESS{{"<b>Current Session</b><br/>Introduction to Programming,<br/>Data Types and Type Conversion<br/><i>Write and run Python in Colab.<br/>Store values. Read input.<br/>Know int, float, str, bool.<br/>Convert types safely.</i>"}}
  end

  subgraph VALUE["Why this matters"]
    direction TB
    COURSE["Course value<br/>Every later Python, API,<br/>and AI lab starts here"]
    REAL["Real-life value<br/>Labelled output, named values,<br/>and correct types — like<br/>UPI amounts and form fields"]
  end

  subgraph FUTURE["Next in the course"]
    direction TB
    M2["Upcoming module<br/><b>APIs, Data and ML Foundations</b><br/>(SQL, APIs)"]
    M3["Upcoming module<br/><b>LLM Foundations and App Dev</b><br/>(Prompts, LLM apps)"]
    M4["Upcoming module<br/><b>Agentic AI from First Principles</b><br/>(Tools, agent loops)"]
  end

  ORIENT ==>|&nbsp;Course Path&nbsp;| CURR
  CURR ==>|&nbsp;First Code&nbsp;| CURRSESS
  CURRSESS ==>|&nbsp;Foundation&nbsp;| COURSE
  CURRSESS ==>|&nbsp;Real-Life Use&nbsp;| REAL
  COURSE ==>|&nbsp;Next Module&nbsp;| M2
  M2 ==>|&nbsp;Next Module&nbsp;| M3
  M3 ==>|&nbsp;Next Module&nbsp;| M4

  classDef prev fill:#EEF4FF,stroke:#7BA3D9,color:#1F3A5F
  classDef now fill:#FFF6D9,stroke:#D4A017,color:#5C4300
  classDef val fill:#E9F7EF,stroke:#7BC99A,color:#1B5E3A
  classDef fut fill:#F4EEFF,stroke:#B39DDB,color:#3D2A6B

  class ORIENT,CURR prev
  class CURRSESS now
  class COURSE,REAL val
  class M2,M3,M4 fut

  linkStyle default stroke-width:3px
```
