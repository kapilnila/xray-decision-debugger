# demo_pipeline/pipeline.py

def run_pipeline(xray):
    # Step 1: Keyword generation
    keywords = ["stainless steel bottle", "insulated water bottle"]

    xray.step(
        "keyword_generation",
        input={"title": "Steel Bottle 32oz", "category": "Sports"},
        output={"keywords": keywords},
        reasoning="Extracted material and product type"
    )

    # Step 2: Candidate search (mock)
    candidates = [
        {"asin": "A1", "price": 45, "rating": 4.5, "reviews": 9000},
        {"asin": "A2", "price": 9, "rating": 3.2, "reviews": 45},
        {"asin": "A3", "price": 35, "rating": 4.3, "reviews": 5000},
    ]

    xray.step(
        "candidate_search",
        input={"keywords": keywords},
        output={"candidates": candidates},
        reasoning="Fetched top mock results"
    )

    # Step 3: Apply filters
    passed = []
    evaluations = []

    for c in candidates:
        price_ok = c["price"] >= 15
        rating_ok = c["rating"] >= 3.8
        reviews_ok = c["reviews"] >= 100

        evaluations.append({
            "asin": c["asin"],
            "price_ok": price_ok,
            "rating_ok": rating_ok,
            "reviews_ok": reviews_ok
        })

        if price_ok and rating_ok and reviews_ok:
            passed.append(c)

    xray.step(
        "apply_filters",
        input={"total": len(candidates)},
        output={"passed": passed},
        metadata={"evaluations": evaluations},
        reasoning="Applied price, rating and review filters"
    )

    # Step 4: Rank & select
    best = max(passed, key=lambda x: x["reviews"])

    xray.step(
        "rank_and_select",
        input={"qualified": passed},
        output={"selected": best},
        reasoning="Selected highest review count"
    )
