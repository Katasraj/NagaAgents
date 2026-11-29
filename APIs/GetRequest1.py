from playwright.async_api import Playwright

def test_example(playwright:Playwright):
    request = playwright.request.new_context()

    response = request.get("http://api.restful-api.dev/objects")
    print(response.status)
    print(response.json())

def test_GetAPI2(playwright:Playwright):
    request = playwright.request.new_context()

    response = request.get("http://api.restful-api.dev/objects/7")
    responseBody = response.json()
    print(responseBody)
    # print(responseBody['name'])
    dataOptions = responseBody["data"]['price']
    print(dataOptions)

    request.dispose() # Release the memory


def test_GetAPI3(playwright:Playwright):
    request = playwright.request.new_context()

    response = request.get("http://api.restful-api.dev/objects/7")
    responseBody = response.json()
    print(responseBody)
    assert 'name' in responseBody
    assert 'id' in responseBody
    assert responseBody['id'] == '7'
    assert responseBody['data']['year'] == 2019
    assert responseBody['data']['price'] == 1849.99

    request.dispose()