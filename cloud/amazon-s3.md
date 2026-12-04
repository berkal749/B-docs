# Amazon S3 — Complete Knowledge Notes

**Source:** AWS S3 Tutorial For Beginners
**Topic:** Amazon Simple Storage Service (S3)
**Video:** https://youtu.be/tfU0JEZjcsg

---

# 1. What is Amazon S3?

## Definition

Amazon S3 stands for **Amazon Simple Storage Service**.

It is an AWS cloud service designed for storing and retrieving data using **Object Storage**.

It was originally launched in 2006 as one of AWS's first services.

Think of S3 as something similar to Google Drive or Dropbox, but designed especially for applications, software systems, and large-scale cloud infrastructure.

### What can we store in S3?

Almost any type of file:

- Images and videos
- HTML, CSS and JavaScript files
- Source code
- JSON and CSV files
- Database backups
- Emails and documents
- ZIP and JAR files
- Large datasets

An individual S3 object can be up to **5 TB** in size.

## Why use S3?

The video highlights several important characteristics:

1. **Scalability:** S3 can support applications that generate and retrieve large amounts of data.
2. **Performance:** It supports high-throughput object storage and low-latency access in appropriate storage classes.
3. **Availability:** AWS designs S3 to keep data accessible even when infrastructure components fail.
4. **Durability:** S3 is designed to protect stored data against loss.
5. **Affordability:** It provides relatively inexpensive storage, particularly for large amounts of data.
6. **Integration:** It works with other AWS services to build sophisticated architectures.

## Common use cases

### A. Website hosting

Store static website files:

- HTML
- CSS
- JavaScript
- Images

### B. Database backups

A database can generate periodic backups or snapshots.

Example:

1. Your database generates a backup every night.
2. The backup is uploaded to S3.
3. You keep the backup for future recovery.

### C. Data processing pipelines

1. An application generates large amounts of data.
2. The data is uploaded to S3.
3. Other AWS services process the data.
4. Processed results can be stored back in S3 or another service.

---

# 2. Core Concepts of S3

There are two fundamental concepts:

## 2.1 Buckets

A **Bucket** is a container used to store objects.

Think of it as the top-level folder of your storage system.

When creating a bucket, you must give it a name.

### Important properties

- Bucket names must be globally unique within the applicable S3 bucket namespace.
- Two different AWS customers cannot create standard general-purpose buckets with the same name.
- A bucket is created in a specific AWS Region.
- A bucket can contain many objects.
- You can organize its content using prefixes that look like folders.

### Example

Imagine creating a bucket called:

`my-company-storage`

Inside it, you organize your content like this:

```text
my-company-storage/
│
├── images/
│   ├── logo.png
│   └── product.png
│
├── backups/
│   ├── backup-01.sql
│   └── backup-02.sql
│
└── documents/
    ├── invoice.pdf
    └── report.pdf
```

**Important:** S3 is object storage, not a traditional filesystem. The folders shown in the console are generally a visual representation of object key prefixes.

## 2.2 Objects

An **Object** is the actual content stored inside an S3 bucket.

Examples:

- `logo.png`
- `backup.sql`
- `report.pdf`
- `data.json`

An object consists of:

- Data: the actual file content.
- Key: the object's name and location within the bucket.
- Metadata: information describing the object.

### What is an Object Key?

The key identifies an object inside its bucket.

Example:

```text
Bucket: my-company-storage

Object Key: images/logo.png
```

The complete object location is identified by the bucket and its key.

### Maximum object size

The video explains that one object can reach a maximum size of 5 TB.

---

# 3. How to Access S3 Objects

The video presents three ways of interacting with S3.

## 3.1 Access through a URL

Objects can be retrieved through HTTP URLs.

Conceptual example:

```text
https://bucket-name.s3.amazonaws.com/object-key
```

For example:

```text
https://my-company-storage.s3.amazonaws.com/images/logo.png
```

### Important security detail

A URL does not automatically make an object publicly accessible.

By default, S3 blocks public access.

To access an object anonymously through a public URL, the bucket/object permissions and public access settings must permit it.

## 3.2 Programmatic access through an SDK

Applications can interact with S3 using AWS SDKs.

The video demonstrates Python's **Boto3 SDK**.

Example:

```python
import boto3

# Create an S3 client
s3 = boto3.client("s3")

# Retrieve an object from S3
my_object = s3.get_object(
    Bucket="my-company-storage",
    Key="images/logo.png"
)
```

### Understanding the code

- `boto3.client("s3")`: creates an S3 client.
- `get_object()`: requests an object from S3.
- `Bucket`: identifies the bucket.
- `Key`: identifies the object inside the bucket.
- `my_object`: contains the response returned by AWS.

The application needs valid AWS credentials and permission to perform the requested operation.

## 3.3 AWS Management Console

You can also interact with S3 through the AWS web interface.

The console allows you to:

- Create buckets.
- Upload objects.
- Download objects.
- Delete objects.
- Browse folders/prefixes.
- Inspect file sizes.
- View modification dates.
- Configure permissions.
- Inspect bucket Regions.

---

# 4. S3 Storage Classes

## What are Storage Classes?

Storage Classes are different storage options that AWS provides depending on how frequently you need to access your data.

Not every application uses its data in the same way.

For example:

- A website needs immediate access to images.
- An application may need occasional access to old documents.
- A company may need to retain backups for several years without frequently retrieving them.

AWS provides different storage classes for these situations.

### The main principle

Generally:

- More frequently accessed data needs faster and more available storage.
- Rarely accessed data can be stored more cheaply.
- Archive data can be stored at a lower cost, but retrieval may take longer.

## Important Storage Classes discussed in the video

### 4.1 S3 Standard

The default general-purpose storage class.

Characteristics:

- High availability.
- Low latency.
- Supports high throughput.
- Suitable for frequently accessed data.

Example:

Images that your website users request regularly.

### 4.2 S3 Intelligent-Tiering

Automatically moves data between access tiers based on changing access patterns.

The goal is to optimize storage costs without requiring you to manually predict how frequently objects will be accessed.

Example:

You have thousands of files, but you don't know which ones users will access frequently.

Intelligent-Tiering can help manage the storage tier automatically.

### 4.3 S3 Standard-Infrequent Access (Standard-IA)

Designed for data that is accessed less frequently but still needs relatively fast retrieval when requested.

Example:

Older database backups that you occasionally need to restore.

### 4.4 S3 Glacier

Designed for archive data.

It provides lower storage costs, but retrieval can involve waiting.

Example:

Old company records that must be retained for compliance purposes.

### 4.5 S3 Glacier Deep Archive

Designed for long-term archival data that is rarely accessed.

Retrieval can take hours, depending on the retrieval option.

Example:

Company records that must be preserved for many years but are almost never needed.

## Storage Class Comparison

| Storage class | Typical use |
|---|---|
| Standard | Frequently accessed data |
| Intelligent-Tiering | Unknown or changing access patterns |
| Standard-IA | Infrequently accessed data |
| Glacier | Archive data |
| Glacier Deep Archive | Long-term archival data |

---

# 5. Hot Data and Cold Data

These are important concepts for understanding storage classes.

## Hot Data

Data that is accessed frequently.

Example:
- Recently uploaded images.
- Active application files.
- Frequently requested documents.

Hot data generally belongs in a storage class designed for frequent access.

## Cold Data

Data that is accessed infrequently.

Example:
- Old backups.
- Historical records.
- Archived documents.

Cold data can often be moved into cheaper storage classes.

## Example: Moving Data Between Storage Classes

Imagine an application storing customer documents.

A possible strategy:

```text
Newly uploaded data
        |
        v
   S3 Standard
        |
        | After 30 days
        v
   S3 Standard-IA
        |
        | After 90 days
        v
      Glacier
        |
        | Long-term retention
        v
  Deep Archive
```

The idea:

- Recently uploaded data is likely to be accessed more frequently.
- Older data is generally accessed less frequently.
- Archived data is retained but rarely retrieved.

This reduces storage costs.

---

# 6. S3 Lifecycle Rules

## What are Lifecycle Rules?

Lifecycle Rules are configurations that automate the movement or expiration of objects over time.

Instead of manually changing storage classes, you define rules and AWS handles the transitions.

### Example

You can configure a lifecycle policy:

1. New objects start in S3 Standard.
2. After 30 days, transition them to Standard-IA.
3. After 90 days, transition them to Glacier.
4. After a defined retention period, optionally expire/delete them.

### Why are Lifecycle Rules useful?

- Reduce storage costs.
- Automate data management.
- Avoid manually moving objects.
- Implement retention policies.
- Manage old data efficiently.

**Important distinction:**

A lifecycle transition changes the storage class.

An expiration action removes objects according to the configured rule.

---

# 7. S3 Security

Security is one of the most important aspects of S3.

The video explains that incorrectly configured buckets have caused serious data leaks.

S3 can store sensitive information such as:

- Personal information.
- Customer records.
- Financial information.
- Application data.
- Business documents.

An incorrectly configured bucket can expose this information to the public.

## 7.1 Block Public Access

By default, S3 blocks public access.

This means that an ordinary newly created bucket is not publicly accessible.

Only authorized identities can access its contents.

AWS also clearly indicates when public access is enabled.

**Important:** Never make a bucket public just because you want your application to retrieve files from it. Private access through IAM permissions or presigned URLs is often more appropriate.

## 7.2 Data Protection

The video discusses two important security mechanisms.

### A. Encryption in Transit

Protects data while it travels between your application and AWS.

Example:

Your application uploads a file to S3 using HTTPS.

The connection is encrypted during transmission.

### B. Encryption at Rest

Protects data while it is stored in S3.

Even after the file has been uploaded, encryption protects the stored content.

S3 supports configurable encryption options.

## 7.3 Access Control Through IAM

IAM stands for **Identity and Access Management**.

It is an AWS service used to control who can access AWS resources and what actions they can perform.

S3 uses IAM and resource-based policies to manage access.

### Example

Imagine a company with three groups:

```text
Company
│
├── Administrators
│   └── Can manage storage resources
│
├── Developers
│   └── Can access application files
│
└── Employees
    └── Can access specific documents
```

You can use IAM permissions and S3 bucket policies to control which users and applications can access particular buckets and objects.

The objective is to give each identity only the permissions it needs.

## 7.4 Auditing and Monitoring

The video discusses three AWS services/features:

### A. S3 Access Logs

Record information about requests made to an S3 bucket.

Useful for understanding who is accessing your resources and what requests are being made.

### B. AWS CloudTrail

Records AWS account activity and API actions.

For example:

- Someone creates a bucket.
- Someone changes a bucket policy.
- An application performs an AWS API operation.

CloudTrail helps you investigate activity in your AWS environment.

### C. Amazon CloudWatch

Provides monitoring and alerting capabilities.

You can configure alarms and notifications based on relevant metrics.

Example:

If a bucket receives an unusual number of requests, you can monitor the relevant metrics and configure an alert.

## 7.5 AWS Infrastructure Security

S3 runs on AWS infrastructure.

By using S3, you benefit from the security architecture and physical infrastructure maintained by AWS.

---

# 8. S3 Is More Than Just Storage

One of the most interesting parts of the video is how S3 integrates with other AWS services.

S3 can act as the central storage component in much larger application architectures.

The video presents four important examples.

## 8.1 Data Ingestion Pipeline: Kinesis Data Firehose + S3

### Scenario

Imagine collecting stock market information.

Every second, different stock tickers generate price updates.

You need to collect and store all this data.

### Architecture

```text
Stock Market Data
        |
        v
Kinesis Data Firehose
        |
        | Collects and batches data
        v
    Amazon S3
        |
        v
  Stored Data Files
```

### How it works

1. Stock market events arrive.
2. Kinesis Data Firehose receives the incoming data.
3. It batches incoming records.
4. When the configured delivery conditions are met, it delivers data to S3.
5. S3 stores the resulting objects.

### Why use this architecture?

- Handles large volumes of incoming data.
- Supports automatic scaling.
- Reduces the need to build custom ingestion infrastructure.
- Integrates directly with S3.

---

## 8.2 S3 Events + AWS Lambda

### What are S3 Events?

S3 can generate event notifications when certain actions happen to objects.

Examples:

- Object created.
- Object removed.
- Object replicated.

These events can trigger other AWS services.

### Scenario

Imagine an application that uploads images.

Whenever a new image arrives, you want to process it automatically.

### Architecture

```text
User Uploads Image
        |
        v
    Amazon S3
        |
        | Object Created Event
        v
    AWS Lambda
        |
        | Processes Image
        v
 Processed Image
        |
        v
    Amazon S3
```

### How it works

1. A user uploads an image to S3.
2. S3 generates an object-created event.
3. The event triggers a Lambda function.
4. Lambda receives information about the bucket and object key.
5. Lambda retrieves the image.
6. It performs processing, filtering, aggregation, or another operation.
7. The result can be uploaded back to S3 or stored elsewhere.

### What is AWS Lambda?

AWS Lambda is a serverless compute service.

It runs your code in response to events without requiring you to manage the underlying servers.

**Important relationship:**

S3 stores the data, while Lambda executes the processing logic.

---

## 8.3 S3 + Amazon Athena

### What is Amazon Athena?

Amazon Athena is a serverless analytics service that allows you to run SQL queries directly against data stored in S3.

You don't necessarily need to move your files into a traditional database just to analyze them.

### Scenario

Imagine you have thousands of JSON files containing customer transactions.

You want to perform SQL queries on them.

### Architecture

```text
JSON Files
    |
    v
 Amazon S3
    |
    v
Amazon Athena
    |
    | SQL Queries
    v
 Query Results
```

### How it works

1. Store JSON or other supported structured data in S3.
2. Configure the data schema and metadata in Athena.
3. Execute SQL queries.
4. Athena reads the data directly from S3.
5. It returns query results.

### Why use Athena?

- No database server to maintain.
- Serverless query execution.
- SQL-based analytics.
- Data remains stored in S3.
- Pay-per-query model.

The video also mentions that Athena uses underlying distributed processing infrastructure.

---

## 8.4 S3 + Amazon QuickSight

### What is Amazon QuickSight?

Amazon QuickSight is a business intelligence service used to build dashboards and visualizations.

It can be used to create:

- Charts.
- Histograms.
- Tables.
- Business dashboards.

The video describes using QuickSight with S3-stored data for analytics visualization.

Conceptually:

```text
Data Files
    |
    v
 Amazon S3
    |
    v
QuickSight / Data Integration
    |
    v
Charts and Dashboards
```

This helps businesses turn stored data into useful visual information.

---

## 8.5 Event-Driven Architecture: S3 + Lambda + AppSync

This is the final architecture example in the video.

### Scenario

Imagine an application where customers upload images.

You want to process those images and notify customers when processing is finished.

### Architecture

```text
Customer
    |
    | Upload Image
    v
 Amazon S3
    |
    | S3 Put Event
    v
 AWS Lambda
    |
    | Image Processing
    v
Processed Result
    |
    v
AWS AppSync
    |
    | GraphQL / Subscription
    v
Customer Notification
```

### How it works

1. The customer uploads an image.
2. S3 stores the original image.
3. S3 triggers a Lambda function.
4. Lambda retrieves and processes the image.
5. The application publishes a notification through AppSync.
6. The customer receives an update that the processed image is ready.

### What is AWS AppSync?

AWS AppSync is a managed service for building GraphQL APIs.

The video describes using its real-time subscription capabilities to notify customers.

The notification mechanism uses a publish/subscribe model, with WebSocket-based communication behind the scenes.

---

# 9. Amazon S3 Pricing

S3 pricing depends on several factors.

The video highlights three main cost factors.

## 9.1 Storage

The amount of data stored in S3.

Generally:

More stored data = Higher storage cost.

## 9.2 Requests and Access

The number and type of requests made against S3.

Examples:

- GET: Retrieve an object.
- PUT: Upload an object.
- Other operations: Depending on the request type.

More requests can result in higher request charges.

## 9.3 Data Transfer

The cost associated with transferring data out of S3.

This is an important factor that developers sometimes forget.

Example:

Your application stores 100 GB in S3.

Users frequently download files from your bucket.

The amount of data transferred out can contribute significantly to the final bill.

**Important:** Storage is not the only cost. You must also consider requests and data transfer.

## Pricing Example From the Video

The instructor provides a hypothetical monthly scenario:

- 100 GB of stored data.
- 10,000 PUT requests.
- 10,000 GET requests.
- 50 GB of data transferred out through the public internet.

The approximate prices presented in the video are:

| Storage class | Monthly example |
|---|---:|
| Standard | $6.76 |
| Infrequent Access | $6.27 |
| Glacier | $5.64 |

These are historical illustrative figures from the video, not current AWS quotes. Actual costs depend on Region, request types, retrieval, minimum storage durations, data transfer, and other pricing details.

## Free Tier Mentioned in the Video

The instructor describes the historical S3 Free Tier as including:

- 5 GB of Standard storage.
- 20,000 GET requests.
- 2,000 PUT requests.

The video says these benefits applied during the first 12 months of an AWS account.

**Note:** AWS Free Tier eligibility and offers have changed over time. Check the current AWS pricing and Free Tier terms before relying on these figures.

---

# 10. Important Terminology

| Term | Meaning |
|---|---|
| Amazon S3 | Simple Storage Service |
| Object Storage | Storing data as objects |
| Bucket | Container for S3 objects |
| Object | Actual stored data |
| Object Key | Identifier of an object within a bucket |
| Storage Class | Storage option based on access requirements |
| Hot Data | Frequently accessed data |
| Cold Data | Infrequently accessed data |
| Lifecycle Rule | Automatically manages object transitions or expiration |
| IAM | Identity and Access Management |
| Encryption at Rest | Protecting stored data |
| Encryption in Transit | Protecting data while being transferred |
| Boto3 | Python SDK for AWS |
| GET Request | Retrieves an object |
| PUT Request | Uploads an object |
| S3 Event | Notification generated by an S3 action |
| AWS Lambda | Serverless compute service |
| Amazon Athena | Serverless SQL analytics service |
| Amazon QuickSight | Business intelligence and visualization service |
| Kinesis Data Firehose | Managed data ingestion and delivery service |
| AWS CloudTrail | Records AWS account activity and API events |
| Amazon CloudWatch | Monitoring and alerting service |
| AWS AppSync | Managed GraphQL API service |

---

# 11. The Big Picture: How Everything Connects

The most important thing to understand is that S3 is not just a place to upload files.

It can be the central storage layer of a cloud architecture.

```text
                    APPLICATION
                         |
                         v
                    Amazon S3
                         |
          +--------------+--------------+
          |              |              |
          v              v              v
       Lambda          Athena        Lifecycle
          |              |              |
          v              v              v
    Data Processing   SQL Analytics  Cost Optimization
          |
          v
      AppSync
          |
          v
    Customer Updates


Other integrations:

Kinesis Data Firehose ---> S3
QuickSight -------------> Data Visualization
IAM --------------------> Access Control
CloudTrail -------------> Auditing
CloudWatch -------------> Monitoring
```

## Key Relationships to Remember

- **S3 + Lambda:** Automatically process objects when events occur.
- **S3 + Athena:** Run SQL queries on data stored in S3.
- **S3 + QuickSight:** Build dashboards using data.
- **S3 + Kinesis Data Firehose:** Ingest large volumes of data.
- **S3 + IAM:** Control who can access objects.
- **S3 + Lifecycle Rules:** Automate storage management and cost optimization.
- **S3 + AppSync:** Build applications that notify customers about processing results.

---

# 12. Final Takeaways

1. S3 is an AWS object storage service.
2. A bucket is a container for objects.
3. An object is the actual stored content.
4. Bucket names must be globally unique within the applicable bucket namespace.
5. S3 objects can be up to 5 TB.
6. Objects can be accessed through URLs, SDKs, and the AWS Console.
7. Public access is blocked by default.
8. Storage classes help optimize storage costs.
9. Lifecycle Rules automate storage transitions and expiration.
10. IAM and bucket policies control access.
11. S3 supports encryption at rest and in transit.
12. CloudTrail and CloudWatch help with auditing and monitoring.
13. S3 integrates with Lambda, Athena, QuickSight, Kinesis Data Firehose, and AppSync.
14. S3 pricing depends on storage, requests, and data transfer.

**The main idea:** Amazon S3 is an object storage foundation that can support everything from simple file storage to large, event-driven, serverless data-processing architectures.
