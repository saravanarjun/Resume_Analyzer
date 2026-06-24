from backend.services.skill_matcher import hybrid_match

resume=[
    "JavaScript",
    "Node.js",
    "ReactJS",
    "Postgres"
]

jd=[
    "JS",
    "Node",
    "React",
    "PostgreSQL"
]

result = hybrid_match(
    resume,
    jd
)

print(result)