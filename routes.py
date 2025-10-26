from fastapi import APIRouter, HTTPException
from redis_client import r
from pydantic import BaseModel
from typing import List, Dict

router = APIRouter()

# ---------------- STRING ----------------
class KeyValue(BaseModel):
    key: str
    value: str

@router.post("/string/set")
async def set_string(data: KeyValue):
    try:
        await r.set(data.key, data.value)
        return {"message": "Key set successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/string/get/{key}")
async def get_string(key: str):
    try:
        value = await r.get(key)
        if value is None:
            raise HTTPException(status_code=404, detail="Key not found")
        return {"key": key, "value": value}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ---------------- HASH ----------------
class HashData(BaseModel):
    key: str
    mapping: Dict[str, str]

@router.post("/hash/set")
async def set_hash(data: HashData):
    try:
        await r.hset(data.key, mapping=data.mapping)
        return {"message": "Hash set successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/hash/get/{key}")
async def get_hash(key: str):
    try:
        result = await r.hgetall(key)
        if not result:
            raise HTTPException(status_code=404, detail="Hash not found")
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ---------------- LIST ----------------
class ListData(BaseModel):
    key: str
    values: List[str]
    direction: str = "right"

@router.post("/list/push")
async def push_list(data: ListData):
    try:
        if data.direction == "right":
            await r.rpush(data.key, *data.values)
        else:
            await r.lpush(data.key, *data.values)
        return {"message": "Values pushed successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/list/get/{key}")
async def get_list(key: str):
    try:
        values = await r.lrange(key, 0, -1)
        if not values:
            raise HTTPException(status_code=404, detail="List not found")
        return {key: values}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ---------------- SET ----------------
class SetData(BaseModel):
    key: str
    members: List[str]

@router.post("/set/add")
async def add_set(data: SetData):
    try:
        await r.sadd(data.key, *data.members)
        return {"message": "Members added successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/set/members/{key}")
async def get_set_members(key: str):
    try:
        members = list(await r.smembers(key))
        if not members:
            raise HTTPException(status_code=404, detail="Set not found")
        return {key: members}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ---------------- SORTED SET ----------------
class ZSetData(BaseModel):
    key: str
    mapping: Dict[str, float]

@router.post("/zset/add")
async def add_zset(data: ZSetData):
    try:
        await r.zadd(data.key, data.mapping)
        return {"message": "ZSet updated successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/zset/get/{key}")
async def get_zset(key: str):
    try:
        result = await r.zrange(key, 0, -1, withscores=True)
        if not result:
            raise HTTPException(status_code=404, detail="ZSet not found")
        return {key: result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
