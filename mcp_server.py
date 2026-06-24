"""
MCP Server — Study Resource Tools
Provides NPTEL, YouTube, GFG, and practice-problem lookups
for the MITAOE CSE (AI & ML) Study Recommender.
"""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("StudyResources")

# ─── Resource databases ───────────────────────────────────────────────────────

NPTEL = {
    "machine learning": ("Introduction to Machine Learning", "https://nptel.ac.in/courses/106106139", "Prof. Balaraman Ravindran, IIT Madras"),
    "deep learning": ("Deep Learning", "https://nptel.ac.in/courses/106106184", "Prof. Mitesh Khapra, IIT Madras"),
    "neural network": ("Deep Learning", "https://nptel.ac.in/courses/106106184", "Prof. Mitesh Khapra, IIT Madras"),
    "data structures": ("Data Structures and Algorithms", "https://nptel.ac.in/courses/106102064", "Prof. Naveen Garg, IIT Delhi"),
    "algorithms": ("Design and Analysis of Algorithms", "https://nptel.ac.in/courses/106101060", "Prof. Abhiram Ranade, IIT Bombay"),
    "python": ("Python for Data Science", "https://nptel.ac.in/courses/106106182", "Prof. Ragunathan Rengasamy, IIT Madras"),
    "computer vision": ("Computer Vision", "https://nptel.ac.in/courses/108105044", "Prof. Rajesh Sinha, IIT Bombay"),
    "nlp": ("Natural Language Processing", "https://nptel.ac.in/courses/106101007", "Prof. Pushpak Bhattacharyya, IIT Bombay"),
    "natural language": ("Natural Language Processing", "https://nptel.ac.in/courses/106101007", "Prof. Pushpak Bhattacharyya, IIT Bombay"),
    "probability": ("Probability and Statistics", "https://nptel.ac.in/courses/111105090", "Prof. Niteesh Sahni, IIT Delhi"),
    "statistics": ("Probability and Statistics", "https://nptel.ac.in/courses/111105090", "Prof. Niteesh Sahni, IIT Delhi"),
    "linear algebra": ("Mathematics for Machine Learning", "https://nptel.ac.in/courses/111108149", "Prof. Usha Bhalla, IIT Madras"),
    "reinforcement learning": ("Reinforcement Learning", "https://nptel.ac.in/courses/106106143", "Prof. Balaraman Ravindran, IIT Madras"),
    "generative ai": ("Generative AI with LLMs", "https://www.coursera.org/learn/generative-ai-with-llms", "DeepLearning.AI"),
    "database": ("Database Management System", "https://nptel.ac.in/courses/106105175", "Prof. D. Janakiram, IIT Madras"),
    "operating system": ("Operating System Fundamentals", "https://nptel.ac.in/courses/106105214", "Prof. Sorav Bansal, IIT Delhi"),
    "computer networks": ("Computer Networks and Internet Protocol", "https://nptel.ac.in/courses/106105183", "Prof. Sujoy Ghosh, IIT Kharagpur"),
    "cloud computing": ("Cloud Computing", "https://nptel.ac.in/courses/106105141", "Prof. Soumya Kanti Ghosh, IIT Kharagpur"),
}

YOUTUBE = {
    "machine learning": ["StatQuest with Josh Starmer — https://youtube.com/@statquest", "Sentdex — https://youtube.com/@sentdex", "Andrew Ng (Coursera ML) — https://youtube.com/playlist?list=PLkDaE6sCZn6FNC6YRfRQc_FbeQrF8BwGI"],
    "deep learning": ["Andrej Karpathy — https://youtube.com/@AndrejKarpathy", "Yannic Kilcher — https://youtube.com/@YannicKilcher", "3Blue1Brown Neural Nets — https://youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi"],
    "neural network": ["3Blue1Brown Neural Nets — https://youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi", "Andrej Karpathy — https://youtube.com/@AndrejKarpathy"],
    "python": ["Corey Schafer — https://youtube.com/@coreyms", "Tech With Tim — https://youtube.com/@TechWithTim", "Sentdex — https://youtube.com/@sentdex"],
    "data structures": ["mycodeschool — https://youtube.com/@mycodeschool", "Abdul Bari — https://youtube.com/@abdul_bari", "CS Dojo — https://youtube.com/@CSDojo"],
    "nlp": ["Hugging Face Course — https://youtube.com/@HuggingFace", "Chris McCormick — https://youtube.com/@ChrisMcCormickML"],
    "natural language": ["Hugging Face Course — https://youtube.com/@HuggingFace", "Stanford CS224N — https://youtube.com/playlist?list=PLoROMvodv4rOSH4v6133s9LFPRHjEmbmJ"],
    "computer vision": ["Sentdex OpenCV — https://youtube.com/@sentdex", "Stanford CS231n — https://youtube.com/playlist?list=PL3FW7Lu3i5JvHM8ljYj-zLfQRF3EO8sYv"],
    "reinforcement learning": ["David Silver RL Course — https://youtube.com/playlist?list=PLqYmG7hTraZDM-OYHWgPebj2MfCFzFObQ", "Arxiv Insights — https://youtube.com/@ArxivInsights"],
    "statistics": ["StatQuest with Josh Starmer — https://youtube.com/@statquest", "Khan Academy Statistics — https://youtube.com/khanacademy"],
    "probability": ["Khan Academy Probability — https://youtube.com/khanacademy", "StatQuest — https://youtube.com/@statquest"],
    "linear algebra": ["3Blue1Brown Essence of Linear Algebra — https://youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab", "Khan Academy Linear Algebra"],
    "generative ai": ["Andrej Karpathy — https://youtube.com/@AndrejKarpathy", "Yannic Kilcher — https://youtube.com/@YannicKilcher"],
    "cloud computing": ["TechWorld with Nana — https://youtube.com/@TechWorldwithNana", "freeCodeCamp Cloud — https://youtube.com/c/freecodecamp"],
}

GFG_TAGS = {
    "machine learning": "https://www.geeksforgeeks.org/machine-learning/",
    "deep learning": "https://www.geeksforgeeks.org/deep-learning-tutorial/",
    "neural network": "https://www.geeksforgeeks.org/neural-networks-a-beginners-guide/",
    "python": "https://www.geeksforgeeks.org/python-programming-language/",
    "data structures": "https://www.geeksforgeeks.org/data-structures/",
    "algorithms": "https://www.geeksforgeeks.org/fundamentals-of-algorithms/",
    "nlp": "https://www.geeksforgeeks.org/natural-language-processing-nlp-tutorial/",
    "natural language": "https://www.geeksforgeeks.org/natural-language-processing-nlp-tutorial/",
    "computer vision": "https://www.geeksforgeeks.org/computer-vision/",
    "statistics": "https://www.geeksforgeeks.org/statistics-for-machine-learning/",
    "reinforcement learning": "https://www.geeksforgeeks.org/what-is-reinforcement-learning/",
    "generative ai": "https://www.geeksforgeeks.org/generative-ai/",
    "cloud computing": "https://www.geeksforgeeks.org/cloud-computing/",
    "database": "https://www.geeksforgeeks.org/dbms/",
}

PAPERS = {
    "machine learning": "https://paperswithcode.com/area/general",
    "deep learning": "https://paperswithcode.com/area/computer-vision",
    "nlp": "https://paperswithcode.com/area/natural-language-processing",
    "natural language": "https://paperswithcode.com/area/natural-language-processing",
    "computer vision": "https://paperswithcode.com/area/computer-vision",
    "reinforcement learning": "https://paperswithcode.com/area/playing-games",
    "generative ai": "https://paperswithcode.com/task/image-generation",
}


def _match(topic: str, db: dict) -> list:
    t = topic.lower()
    return [v for k, v in db.items() if k in t or any(w in k for w in t.split())]


# ─── MCP Tools ────────────────────────────────────────────────────────────────

@mcp.tool()
def get_nptel_courses(topic: str) -> str:
    """Find NPTEL courses relevant to an engineering topic. Returns title, URL, and instructor."""
    matches = _match(topic, NPTEL)
    if not matches:
        return f"Search NPTEL: https://nptel.ac.in/course.html?search={topic.replace(' ', '+')}"
    lines = [f"📘 {title}\n   URL: {url}\n   Instructor: {inst}" for title, url, inst in matches]
    return "\n\n".join(lines)


@mcp.tool()
def get_youtube_resources(topic: str) -> str:
    """Find YouTube channels and playlists for learning a topic."""
    matches = _match(topic, YOUTUBE)
    if not matches:
        return f"Search YouTube: https://www.youtube.com/results?search_query={topic.replace(' ', '+')}+tutorial"
    flat = [item for sublist in matches for item in sublist]
    return "🎬 YouTube Resources:\n" + "\n".join(f"  • {r}" for r in flat[:6])


@mcp.tool()
def get_gfg_resources(topic: str) -> str:
    """Get GeeksForGeeks article/tutorial links for a topic."""
    matches = _match(topic, GFG_TAGS)
    if not matches:
        return f"Search GFG: https://www.geeksforgeeks.org/?s={topic.replace(' ', '+')}"
    return "🌐 GeeksForGeeks:\n" + "\n".join(f"  • {url}" for url in matches)


@mcp.tool()
def get_papers_with_code(topic: str) -> str:
    """Get Papers with Code links for state-of-the-art research on a topic."""
    matches = _match(topic, PAPERS)
    base = matches[0] if matches else "https://paperswithcode.com"
    return f"📄 Papers with Code: {base}\n   Browse SOTA benchmarks and linked implementations."


@mcp.tool()
def get_practice_problems(topic: str) -> str:
    """Get practice problem sources: LeetCode, Kaggle, and subject-specific resources."""
    slug = topic.lower().replace(" ", "-")
    return (
        f"✏️ Practice Resources for '{topic}':\n"
        f"  • LeetCode: https://leetcode.com/tag/{slug}/\n"
        f"  • Kaggle Notebooks: https://www.kaggle.com/search?q={topic.replace(' ', '+')}\n"
        f"  • GFG Practice: https://www.geeksforgeeks.org/explore?category={slug}\n"
        f"  • HackerRank: https://www.hackerrank.com/domains/ai\n"
        f"  • W3Schools Quiz: https://www.w3schools.com/quiztest/quiztest.asp?qtest={slug}"
    )


if __name__ == "__main__":
    mcp.run()
