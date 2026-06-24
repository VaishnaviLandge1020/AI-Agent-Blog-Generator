from research_agent import research_agent
from analysis_agent import analysis_agent
from writer_agent import writer_agent

topic = input("Enter Topic: ")

print("\nResearch Agent Working...")
research = research_agent(topic)

with open("research_output.txt", "w", encoding="utf-8") as f:
    f.write(research)

print("Research Completed")

print("\nAnalysis Agent Working...")
analysis = analysis_agent(research)

with open("analysis_output.txt", "w", encoding="utf-8") as f:
    f.write(analysis)

print("Analysis Completed")

print("\nWriter Agent Working...")
blog = writer_agent(
    topic,
    research,
    analysis
)

with open("generated_blog.txt", "w", encoding="utf-8") as f:
    f.write(blog)

print("Blog Generated Successfully")

print("\nFiles Created:")
print("- research_output.txt")
print("- analysis_output.txt")
print("- generated_blog.txt")