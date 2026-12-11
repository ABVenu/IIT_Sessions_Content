```mermaid
flowchart TB
  %% Mental model: Operators and Conditional Statements — IITP-AAI-EN-I-2612

  subgraph FOUNDATION["Foundation"]
    direction TB
    ORIENT["Previous module<br/><b>Program Orientation</b><br/>(Expectations, course map)"]
    CURR["Current Module Until Previous Session<br/><b>Python Programming and Developer Skills</b><br/>(Colab, variables, types,<br/>input and conversion)"]
  end

  subgraph LIVE["This lecture"]
    direction TB
    CURRSESS{{"<b>Current Session</b><br/>Operators and Conditional Statements<br/><i>Calculate with // and %.<br/>Respect precedence.<br/>Build boolean rules.<br/>Branch with if / elif / else.</i>"}}
  end

  subgraph VALUE["Why this matters"]
    direction TB
    COURSE["Course value<br/>Every later loop, function,<br/>and API check reuses<br/>expressions and decisions"]
    REAL["Real-life value<br/>Pass rules, fares, discounts,<br/>and eligibility — same as<br/>forms and policy checks"]
  end

  subgraph FUTURE["Next in the course"]
    direction TB
    M2["Upcoming module<br/><b>APIs, Data and ML Foundations</b><br/>(SQL, APIs, Pandas)"]
    M3["Upcoming module<br/><b>LLM Foundations and App Dev</b><br/>(Prompts, structured JSON)"]
    M4["Upcoming module<br/><b>Agentic AI from First Principles</b><br/>(Tools, agent loops)"]
  end

  ORIENT ==>|&nbsp;Course Path&nbsp;| CURR
  CURR ==>|&nbsp;Decisions&nbsp;| CURRSESS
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