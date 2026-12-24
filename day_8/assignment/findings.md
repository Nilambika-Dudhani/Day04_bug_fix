# Day 7 findings

Name:
Mentor:

## Part 1: Requests and responses

| # | Method | URL | Status code | What came back (one line) |
|---|---|---|---|---|
| 1 | GET | `/products` |200 |It is displaying all the product details from the project |
| 2 | GET | `/products?category=fashion` |200 |It displayed 2 product details of fashion category |
| 3 | GET | `/products/P103` |200 | It rendered P103 product details(cotton tshirt)|
| 4 | GET | `/products/p103` |200 | It rendered P103 product details(cotton tshirt)|
| 5 | GET | `/products/P999` |404 | product not found|
| 6 | GET | `/price-table/P103?qty=3` |200 | shoowing products price table with required quantity|
| 7 | GET | `/price-table/P103?qty=three` | 422| validation error in input field it is not taking qty=three it is showing only integer can be accepted|
| 8 | POST | `/products/P106` | 201|Product added |
| 9 | POST | `/products/P106` (again) |400 |Bad request product already exists|
| 10 | POST | `/products/P107` |400 |Bad request because in query input only product name and price was added rest stock and categroy not added|
| 11 | PUT | `/products/P103` (full body) |200 | product replaced|
| 12 | PUT | `/products/P103` (price only) |422 | unprocessable content|
| 13 | PATCH | `/products/P101` |200 | product price updated|
| 14 | DELETE | `/products/P106` |200 | product deleted|
| 15 | DELETE | `/products/P106` (again) |404 | product not found|

1. In request 2, is `category=fashion` a path parameter or a query parameter? How can you tell?
Ans: it is the query parameter because it comes after ? and this query parameter is used for filter condition
2. Requests 8 and 9 send exactly the same thing. Why are the status codes different?
Ans: In 8 and 9 request when 8th request is sent it is creating the new product and adding it but in request 9 again we are trying to add same product that's why it is giving different error code 400 bad request this product already exists
3. Requests 12 and 13 both send only a price. Why does one fail and the other work?
Ans: Request 12 uses PUT method and PUT method needs all parameter to update the product details and request 13 uses PATCH method it can update data with given parameters only that's why in request 13 data is updated with price only
4. Request 7 gives 422 and request 10 gives 400. Both are client mistakes. What's the difference between them?
Ans:Request 7 gives 422 because the quantity should be an integer, but we entered text (three). The API rejects it during input validation.
Request 10 gives 400 because the request reaches the API, but the product information is incomplete or invalid according to its business rules.
5. What changed when you ran request 1 again after request 13?
The price of product P101 changed to 13999. Its other details remained unchanged because PATCH updates only the specified field.

## Part 2: Inside a request and a response

1. In the **Curl** box of a POST request, write down the method, the URL, one header and the body.
Ans:- Method: POST
      URL: http://127.0.0.1:5002/products/P108
      Header: Content-Type: application/json
      Body:{
            "name": "Blue Pen",
            "category": "Stationery",
            "price": 20,
            "stock": 50
            }
2. What is the first line of the `curl -i` output? What are its three parts?
Ans: - HTTP/1.1 – HTTP protocol version.
       200 – Status code.
       OK – Status message.
3. What is the `content-type` of the response? What does it tell the client?
Ans: content-type tell the in which format the response has been written
Ex- application/json this tells response is in json format
4. What status code did `DELETE /products` give, and why?
Ans:- Status Code: 405 Method Not Allowed
The endpoint does not support the DELETE method. The API may allow other methods, such as GET, on that path.
5. Copy one line from the server's log and point out the method, the path and the status code.
Ans: 127.0.0.1:62411 - "POST /products/P108 HTTP/1.1" 201 Created
Method : get
Path: products/P108
Status: Created
6. In the browser's Network tab, what is the **Request Method** and **Status Code** of `/products/P103`?
Ans: Request method: GET
Status Code: 200
7. `/products/P999` and `/productz` are both 404. Who wrote each message, and why are they different?
Ans: /products/P999 generates the 404 because the requested product does not exists and /productz generates the 404 because it is entering wrong URL path

## Part 3: Exploring FastAPI

1. What does `--reload` do?
Ans:It automatically restarts the FastAPI server whenever we make changes to the code. It is useful during development.
2. What is the difference between `/docs` and `/redoc`?
Ans:- /docs provides interactive API documentation using Swagger UI. We can test API endpoints directly. /redoc provides API documentation in a readable and organized format.
3. What is `/openapi.json`, and how is it related to `/docs`?
Ans:/openapi.json contains the API specification in JSON format, including endpoints, methods, parameters and response details.
FastAPI generates this specification automatically, and /docs uses it to display interactive API documentation.
4. How does FastAPI decide whether a function parameter is a path parameter or a query parameter?
Ans: - If the parameter is included in the URL path, FastAPI treats it as a path parameter.
If it is not included in the path, FastAPI treats it as a query parameter by default (for simple types such as strings and integers).
Example:
/products/{product_id} – Path parameter.
/search?q=pen – Query parameter.
5. What happens if a query parameter has no default value and the URL doesn't include it? (Try `/search` with no `q` after you build Task 2.)
FastAPI returns 422 Unprocessable Entity because the required query parameter is missing.
For example:
/search
The q parameter is required in our practice file.
6. Write one thing you found in the FastAPI documentation that we didn't cover in class.
Ans: FastAPI automatically generates interactive API documentation using Swagger UI and ReDoc based on the API code and type annotations.
