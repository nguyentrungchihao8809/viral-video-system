class RedisKeys:
    # Task status: viral:job:{job_id}
    JOB_STATUS = "viral:job:{}"
    # Cache trends: viral:trend:snapshot:{platform}
    TREND_CACHE = "viral:trend:snapshot:{}"
