← [上一页: 4.5.6 EpGetAll 获取所有设备信息](CloudAPI-4.5.6-EpGetAll-获取所有设备信息) | [下一页: 4.5.8 EpSet 控制设备](CloudAPI-4.5.8-EpSet-控制设备)

---

### 4.5.7 EpGet 获取指定设备信息

#### 4.5.7.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                              |
|:--------------------|:-----------------|:---|:--------------------------------|
| Interface Name      | EpGet            |    | 获取设备信息                          |
| Partial URL         | api.EpGet        | Y  |                                 |
| Content Type        | application/json | Y  |                                 |
| HTTP Method         | POST             | Y  |                                 |
| **Request Content** | **system**       |    |                                 |
|                     | &emsp;`ver`      | Y  | 1.0                             |
|                     | &emsp;`lang`     | Y  | en                              |
|                     | &emsp;`sign`     | Y  | 签名值                             |
|                     | &emsp;`userid`   | Y  | User ID                         |
|                     | &emsp;`appkey`   | Y  | appkey                          |
|                     | &emsp;`did`      | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒    |
|                     | **method**       | Y  | EpGet                           |
|                     | **params**       |    |                                 |
|                     | &emsp;`agt`      | Y  | 欲查询设备的agt，为EpGetAll返回时信息        |
|                     | &emsp;`me`       | Y  | 欲查询设备me，为EpGetAll返回时信息          |
|                     | **id**           | Y  | 消息id号                           |

#### 4.5.7.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/api.EpGet`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpGet",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447639497,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {
    "agt": "A3EAAABdADQQxxxxxxxxxx",
    "me": "2711"
  }
}
```

##### 签名原始字符串：

```
method:EpGet, agt:A3EAAABdADQQxxxxxxxxxX,me:2711, time:1447639497,userid:1111111,usertoken:UsERToKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": [
    {
      "agt": "A3EAAABdADQQxxxxxxxxxx",
      "me": "2711",
      "devtype": "SL_Sw_IF2",
      "name": "流光开关",
      "stat": 1,
      "data": {
        "L1": {
          "type": 129,
          "val": 1,
          "name": "客厅"
        },
        "L2": {
          "type": 128,
          "val": 0,
          "name": "餐厅"
        }
      },
      "lDbm": -35,
      "lHeart": 1539143970
    }
  ]
}
```


---

← [上一页: 4.5.6 EpGetAll 获取所有设备信息](CloudAPI-4.5.6-EpGetAll-获取所有设备信息) | [下一页: 4.5.8 EpSet 控制设备](CloudAPI-4.5.8-EpSet-控制设备)

[📋 返回目录](Home)