
def ask_weaviate_rag(
    question,
    collection,
    embedding_model,
    tokenizer,
    model,
    k=2
):

    question_vector = embedding_model.encode(
        question
    ).tolist()

    response = collection.query.near_vector(
        near_vector=question_vector,
        limit=k
    )

    context = "\n\n".join(
        [obj.properties["text"] for obj in response.objects]
    )

    prompt = f"""
Answer the question using only the context below.

Context:
{context}

Question:
{question}

Answer clearly:
"""

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True
    )

    outputs = model.generate(
        **inputs,
        max_new_tokens=120
    )

    answer = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    return answer
