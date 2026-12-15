from services.llm_service import generate_answer


question = "What should students bring to examinations?"

context = """
Source: exam_rules.md

Students must bring their hall ticket to examinations.
Students should arrive before the examination begins.
"""


answer = generate_answer(question, context)

print("\nQuestion:", question)

print("\nGemini Answer:")
print(answer)