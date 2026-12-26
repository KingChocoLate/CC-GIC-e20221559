# Cloud Lab 7 Submission — API Gateway and DynamoDB

Copy this template to `cc-lab-YOUR_ID/lab7/README.md` in your own repository. Follow [the instructions](lab7-instruction.md). Put your screenshots in `lab7/images/` and your three scripts in `lab7/`.

- **Student name:** Sophat Odom
- **Student ID:** e20221559
- **Learner Lab user name:** Sophat Odom
- **Date completed:** 26/12/2026

---

## 1. DynamoDB table

![Fruits table](images/01-dynamodb-table.png)

## 2. Table items

![Items in the Fruits table](images/02-dynamodb-items.png)

## 3. REST API resources

![API resources and methods](images/03-api-resources.png)

## 4. GET mapping template

![GET mapping template](images/04-get-mapping-template.png)

## 5. POST /fruit

![POST request](images/05-post-request.png)

## 6. GET /fruit/{name}

![GET request](images/06-get-request.png)

## 7. Stage and Invoke URL

![Stage v1](images/07-stage.png)

## Scripts

- [populate_table.py](populate_table.py)
- [get_fruit.py](get_fruit.py)
- [add_fruit.py](add_fruit.py)

---

## Questions

1. `Apple / Red` and `Apple / Green` are two separate items. Why does DynamoDB accept two items with the same `Name`?
- DynamoDB uses a composite primary key consisting of `Name` (partition key) and `Color` (sort key). Since the colors are different, both items have unique primary keys.
2. Your API's `GET` method sends a `POST` request to DynamoDB. Explain why.
- The client uses `GET` to retrieve data, but DynamoDB’s `GetItem` operation requires an HTTP `POST` request with a JSON body.
3. What does a mapping template do? Use your GET template as the example: where does each value come from?
- A mapping template converts the incoming request into the JSON format DynamoDB expects. For `GET /fruit/Apple?color=Red`:
    - `TableName` is hardcoded as `Fruits`.
    - `Name` comes from the path parameter (`Apple`).
    - `Color` comes from the query parameter (`Red`).
    - `S` indicates a string data type.
4. What happened when you called `GET /fruit/Apple` **without** the `color` parameter? Why?
- The request should fail because `color` is required. DynamoDB’s `GetItem` needs both `Name` and `Color` to identify a specific item.
5. This API has no server and no Lambda function. Name one advantage and one limit of integrating API Gateway directly with DynamoDB.
- **Advantage:** Less maintenance because there is no server or Lambda function to manage.
- **Limit:** Complex business logic is harder to implement using mapping templates alone.

## Problems and how I solved them (optional)

## AI note (optional)

One suggestion an AI tool gave you and how you checked it.

## Clean up

- [x] `FruitsAPI` deleted.
- [x] `Fruits` table deleted.
