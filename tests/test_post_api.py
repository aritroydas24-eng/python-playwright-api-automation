import pytest

def test_get_posts(api_client):
    response = api_client.get("/posts")
    print(f"Response: {response.json()}")
    assert response.status_text == "OK"
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_get_post_comments(api_client):
    response = api_client.get("/posts/1/comments")
    print(f"Response: {response.json()}")
    assert response.status_text == "OK"
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0
