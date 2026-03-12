def generate_suggestions(matched_skills, missing_skills):
    suggestions = []
    
    if matched_skills:
        suggestions.append(f"Great! You have the following skills that match the job requirements: {', '.join(matched_skills)}.")
    
    if missing_skills:
        suggestions.append(f"To improve your chances, consider gaining experience or certifications in the following areas: {', '.join(missing_skills)}.")
    
    return " ".join(suggestions)