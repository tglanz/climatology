# S3 CLI Cheatsheet

Set `LOCAL_DIR` to the local directory to transfer, `BUCKET_URI` to the S3
bucket URI, and `REMOTE_URI` to the destination prefix within that bucket.
The commands do not require a particular project directory layout.

### Basic Navigation

| Action | Command |
| :--- | :--- |
| **List Top-level** | `aws s3 ls "$BUCKET_URI"` |
| **List Recursively** | `aws s3 ls "$BUCKET_URI" --recursive --human-readable` |
| **Check Remote Size** | `aws s3 ls "$REMOTE_URI" --recursive --summarize` |

### Uploading (Local to S3)

| Action | Command |
| :--- | :--- |
| **Upload Single File** | `aws s3 cp "$LOCAL_DIR/checkpoint.pt" "$REMOTE_URI/"` |
| **Upload Full Directory** | `aws s3 cp "$LOCAL_DIR/" "$REMOTE_URI/" --recursive` |
| **Sync (Upload New/Changed)** | `aws s3 sync "$LOCAL_DIR/" "$REMOTE_URI/"` |

### Downloading (S3 to Local)

| Action | Command |
| :--- | :--- |
| **Download Single File** | `aws s3 cp "$REMOTE_URI/results.nc" "$LOCAL_DIR/"` |
| **Download Full Directory** | `aws s3 cp "$REMOTE_URI/" "$LOCAL_DIR/" --recursive` |
| **Sync (Download Missing)** | `aws s3 sync "$REMOTE_URI/" "$LOCAL_DIR/"` |

### Advanced Operations

| Action | Command |
| :--- | :--- |
| **Dry Run (Preview)** | `aws s3 sync "$LOCAL_DIR/" "$REMOTE_URI/" --dryrun` |
| **Filter by Extension** | `aws s3 sync "$LOCAL_DIR/" "$REMOTE_URI/" --exclude "*" --include "*.nc"` |
| **Remove from S3** | `aws s3 rm "$REMOTE_URI/" --recursive` |

---

### Transfer options

* **Size-Only Sync:** Skips MD5 checksums; essential for fast overhead on large datasets.
    * `aws s3 sync "$LOCAL_DIR/" "$REMOTE_URI" --size-only`
* **Performance Tuning:** Increase concurrency for parallel file transfers.
    * `aws configure set s3.max_concurrent_requests 20`
* **Large File Handling:** Optimize for high-resolution spectral tensors.
    * `aws configure set s3.multipart_threshold 64MB`
    * `aws configure set s3.multipart_chunksize 16MB`
