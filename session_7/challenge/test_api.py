import pytest
from django.urls import reverse
from challenge.models import BlogPost

LIST_URL = "/api/blogposts/"

# LIST endpoint — GET /api/blogposts/
@pytest.mark.django_db
def test_list_returns_200(api_client):
    """The list endpoint should always respond with HTTP 200."""
    response = api_client.get(LIST_URL)
    assert response.status_code == 200

@pytest.mark.django_db
def test_list_empty_database(api_client):
    """With no posts in the DB, the list endpoint returns an empty array."""
    response = api_client.get(LIST_URL)
    assert response.json() == []

@pytest.mark.django_db
def test_list_returns_all_posts(api_client, multiple_posts):
    """The list endpoint returns one entry per post in the database."""
    response = api_client.get(LIST_URL)
    assert response.status_code == 200
    assert len(response.json()) == len(multiple_posts)

@pytest.mark.django_db
def test_list_response_structure(api_client, single_post):
    """Each item in the list contains the expected fields."""
    response = api_client.get(LIST_URL)
    item = response.json()[0]
    assert "id" in item
    assert "title" in item
    assert "content" in item
    assert "published_date" in item

@pytest.mark.django_db
def test_list_ordered_by_published_date_desc(api_client, multiple_posts):
    """Posts are returned newest-first."""
    response = api_client.get(LIST_URL)
    dates = [item["published_date"] for item in response.json()]
    assert dates == sorted(dates, reverse=True)

# CREATE endpoint — POST /api/blogposts/
@pytest.mark.django_db
def test_create_post_returns_201(api_client):
    """POSTing valid data creates a post and returns HTTP 201."""
    payload = {"title": "New Post", "content": "Some content."}
    response = api_client.post(LIST_URL, payload, format="json")
    assert response.status_code == 201

@pytest.mark.django_db
def test_create_post_persists_to_db(api_client):
    """After a successful POST, the post exists in the database."""
    payload = {"title": "Saved Post", "content": "Persisted content."}
    api_client.post(LIST_URL, payload, format="json")
    assert BlogPost.objects.filter(title="Saved Post").exists()

@pytest.mark.django_db
def test_create_post_returns_created_data(api_client):
    """The response body of a POST contains the newly created post's data."""
    payload = {"title": "Response Check", "content": "Hello."}
    response = api_client.post(LIST_URL, payload, format="json")
    data = response.json()
    assert data["title"] == "Response Check"
    assert data["content"] == "Hello."
    assert "id" in data

# Parametrised: missing required fields → 400
@pytest.mark.django_db
@pytest.mark.parametrize("payload,missing_field", [
    ({"content": "No title here."}, "title"),
    ({"title": "No content here."}, "content"),
    ({}, "title"),
])
def test_create_post_missing_required_field(api_client, payload, missing_field):
    """POSTing without a required field should return HTTP 400."""
    response = api_client.post(LIST_URL, payload, format="json")
    assert response.status_code == 400
    assert missing_field in response.json()

# DETAIL endpoint — GET /api/blogposts/<id>/
@pytest.mark.django_db
def test_detail_returns_200(api_client, single_post):
    """Fetching an existing post by ID returns HTTP 200."""
    response = api_client.get(f"{LIST_URL}{single_post.pk}/")
    assert response.status_code == 200

@pytest.mark.django_db
def test_detail_returns_correct_post(api_client, single_post):
    """The detail endpoint returns data for the correct post."""
    response = api_client.get(f"{LIST_URL}{single_post.pk}/")
    data = response.json()
    assert data["id"] == single_post.pk
    assert data["title"] == single_post.title

@pytest.mark.django_db
def test_detail_nonexistent_post_returns_404(api_client):
    """Requesting a post that doesn't exist should return HTTP 404."""
    response = api_client.get(f"{LIST_URL}99999/")
    assert response.status_code == 404

# UPDATE endpoint — PATCH /api/blogposts/<id>/
@pytest.mark.django_db
def test_patch_updates_title(api_client, single_post):
    """PATCHing the title of a post updates it in the database."""
    response = api_client.patch(
        f"{LIST_URL}{single_post.pk}/",
        {"title": "Updated Title"},
        format="json",
    )
    assert response.status_code == 200
    single_post.refresh_from_db()
    assert single_post.title == "Updated Title"

# DELETE endpoint — DELETE /api/blogposts/<id>/
@pytest.mark.django_db
def test_delete_removes_post(api_client, single_post):
    """DELETEing a post removes it from the database and returns 204."""
    pk = single_post.pk
    response = api_client.delete(f"{LIST_URL}{pk}/")
    assert response.status_code == 204
    assert not BlogPost.objects.filter(pk=pk).exists()