def create_html_tag(tag ,**attributes):
    result = f"<{tag} "
    for key ,value in attributes .items():
        result+=f"{key} = {value} "
    result += f">"
    return result

print(create_html_tag("a",href = "https://google.com", target="_blank"))