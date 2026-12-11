# Cloud Lab 6 Submission — S3 Events with AWS Lambda

Copy this template to `cc-lab-YOUR_ID/lab6/README.md` in your own repository. Follow [the instructions](lab6-instruction.md). Put your screenshots in `lab6/images/` and your function code in `lab6/lambda_function.py`.

- **Student name:**
- **Student ID:**
- **Learner Lab user name:**
- **Bucket name:**
- **Date completed:**

---

## Files sorted by type

![Uploaded file moved into its type folder](images/01-s3-organized.png)

Which files did you upload, and which folders did the function create?

## CloudWatch logs

![CloudWatch log events](images/02-cloudwatch-logs.png)

## Function code

My function code is in [lambda_function.py](lambda_function.py).

---

## Questions

1. Describe, step by step, what happens from the moment you click **Upload** until the log line appears in CloudWatch. Name each AWS service involved.
- When I click **Upload**, Amazon S3 stores the file and generates a PUT event. This event triggers AWS Lambda, which uses LabRole from AWS IAM to access the bucket. The function identifies the file extension, copies the file into its corresponding folder, deletes the original file, and counts the files of each type. Finally, the output is printed to Amazon CloudWatch Logs.
2. Why was the trigger limited to **PUT** events? What would happen with **All object create events**?
- The trigger is limited to **PUT** events to prevent Lambda from triggering itself. With **All object create events**, `copy_object()` would trigger the function again, causing it to copy the file onto itself, fail, and retry.
3. The function uses `LabRole`. Which two permissions does this role need for the function to work?
- The `LabRole` needs two permissions:
    - **S3 access:** to read, copy, delete and list objects.
    - **CloudWatch Logs access:** to create and write logs.
4. You never started or stopped a server in this lab. Who runs your code, and what do you pay for?
- AWS Lambda runs the code and manages the underlying servers for us. We only pay for the number of requests and the compute resources used during execution, not for idle servers.

## Problems and how I solved them (optional)

## AI note (optional)

One suggestion an AI tool gave you and how you checked it.

## Clean up

- [x] Lambda function deleted.
- [x] S3 bucket emptied and deleted.