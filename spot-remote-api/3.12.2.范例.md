← [上一页: 3.12.1.JSON请求数据格式](SPOT-3.12.1.JSON请求数据格式) | [下一页: 3.13.GetACCodes 获取空调遥控器红外码](3.13.GetACCodes-获取空调遥控器红外码)

---

### 3.12.2.范例

• 我们假定：

- appkey为APPKEY_XXXXXXXX，实际需要填写真实数据
- apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据
- usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据
- sign为SIGN_XXXXXXXX，实际需要填写真实签名数据

• 请求地址：svrurl+PartialURL，例如：https://api.ilifesmart.com/app/irapi.GetCodes

• 请求信息：

```json
{
  "id": 957,
  "method": "GetCodes",
  "params": {
    "category": "tv",
    "brand": "tcl",
    "idx": "005.irxs",
    "keys": "[\"POWER\",\"1\",\"2\",\"3\"]"
  },
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "10001",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447641115,
    "sign": "SIGN_xxxxxxxx"
  }
}
```

• 签名原始字符串：

```
method:GetCodes
brand:tcl
category:tv
idx:005.irxs
keys:"[\"POWER\",\"1\",\"2\",\"3\"]"
time:1470026256
userid:10001
usertoken:10001
appkey:APPKEY_xxxxxxxx
apptoken:APPTOKEN_xxxxxxxx
```

• 回复信息：

```json
{
  "code": 0,
  "id": 957,
  "message": {
    "params": {
      "category": "tv",
      "brand": "tcl",
      "idx": "005.irxs",
      "key": "4"
    },
    "codes": {
      "2": {
        "data": "018B4F0538016F4F3E57FF57FDFFFF5554FF0001AD8B0360014F6F0340C2",
        "type": 1
      },
      "3": {
        "data": "018B4F0538016F4F3E57FF57FF7FFDD554FF0001AD8B0360014F6F0340C2",
        "type": 1
      },
      "POWER": {
        "data": "018B4F0538016F4F3E57FF57FFDDFD7754FF0001AD8B0360014F6F0340C2",
        "type": 1
      },
      "1": {
        "data": "018B4F0538016F4F3E57FF57FFFFFD5554FF0001AD8B0360014F6F0340C2",
        "type": 1
      }
    }
  }
}
```


---

← [上一页: 3.12.1.JSON请求数据格式](SPOT-3.12.1.JSON请求数据格式) | [下一页: 3.13.GetACCodes 获取空调遥控器红外码](3.13.GetACCodes-获取空调遥控器红外码)

[📋 返回目录](Home)