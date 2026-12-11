```mermaid
flowchart TB
  subgraph FOUNDATION["Foundation"]
    direction TB
    PRIOR["Current Module Until Previous Session<br/><b>Python Programming and Developer Skills</b><br/>(Colab, variables, operators,<br/>if/elif/else, strings)"]
  end

  subgraph LIVE["This lecture"]
    direction TB
    CURRSESS{{"<b>Current Session</b><br/>Lists and Dictionaries<br/><i>Ordered lists with append.<br/>Key-value dicts.<br/>get() and in.</i>"}}
  end

  subgraph VALUE["Why this matters"]
    direction TB
    COURSE["Course value<br/>JSON, APIs, and tables<br/>are lists and dicts"]
    REAL["Real-life value<br/>Rosters, carts, profiles,<br/>and settings maps"]
  end

  subgraph FUTURE["Next in the course"]
    direction TB
    M2["Upcoming module<br/><b>APIs, Data and ML Foundations</b><br/>(SQL, Pandas)"]
    M3["Upcoming module<br/><b>LLM Foundations and App Dev</b><br/>(Prompts, JSON)"]
    M4["Upcoming module<br/><b>Agentic AI from First Principles</b><br/>(Tools, agents)"]
  end

  PRIOR ==>|&nbsp;Collections&nbsp;| CURRSESS
  CURRSESS ==>|&nbsp;Foundation&nbsp;| COURSE
  CURRSESS ==>|&nbsp;Real-Life Use&nbsp;| REAL
  COURSE ==>|&nbsp;Next Module&nbsp;| M2
  M2 ==>|&nbsp;Next Module&nbsp;| M3
  M3 ==>|&nbsp;Next Module&nbsp;| M4

  classDef prev fill:#EEF4FF,stroke:#7BA3D9,color:#1F3A5F
  classDef now fill:#FFF6D9,stroke:#D4A017,color:#5C4300
  classDef val fill:#E9F7EF,stroke:#7BC99A,color:#1B5E3A
  classDef fut fill:#F4EEFF,stroke:#B39DDB,color:#3D2A6B

  class PRIOR prev
  class CURRSESS now
  class COURSE,REAL val
  class M2,M3,M4 fut

  linkStyle default stroke-width:3px
```