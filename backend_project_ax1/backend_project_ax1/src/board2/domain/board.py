from dataclasses import dataclass

@dataclass
class Author: # V0
    author_id: str
    author_name: str

@dataclass
class Post: # 엔티티
    post_id: int # 게시글 번호
    author: Author
    