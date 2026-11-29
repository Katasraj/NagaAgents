from playwright.async_api import Playwright
import json

def test_example(playwright:Playwright):
    request = playwright.request.new_context()

    fileInput = open("/APIs/inputFile1.json", "r")
    outputData = json.load(fileInput)

    response = request.get("http://api.restful-api.dev/objects/7")

    response_body = response.json()
    print(response_body)

    assert response_body == outputData

    request.dispose()


def test_get2(playwright:Playwright):
    request = playwright.request.new_context()

    fileInput = open("/Users/nagamurali.kotari/Documents/NAGA/ML/langchain-course/APIs/inputFile2.json", "r")
    outputData = json.load(fileInput)

    response = request.get("http://restful-booker.herokuapp.com/booking/1")
    print(response.status)

    response_body = response.json()
    print(response_body)

    assert response_body == outputData

    request.dispose()