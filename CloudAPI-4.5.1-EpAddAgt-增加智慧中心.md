← [上一页: 4.5 接口定义](CloudAPI-4.5-接口定义) | [下一页: 4.5.2 EpDeleteAgt 删除智慧中心](CloudAPI-4.5.2-EpDeleteAgt-删除智慧中心)

---

### 4.5.1 EpAddAgt 增加智慧中心

#### 4.5.1.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                              |
|:--------------------|:-----------------|:---|:--------------------------------|
| Interface Name      | EpAddAgt         |    | 增加智慧中心                          |
| Partial URL         | api.EpAddAgt     | Y  |                                 |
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
|                     | **method**       | Y  | EpAddAgt                        |
|                     | **params**       |    |                                 |
|                     | &emsp;`sn`       | Y  | 通过发现协议获取的AGT字段或智慧中心背部条码         |
|                     | &emsp;`name`     | Y  | 智慧中心名称                          |
|                     | **id**           | Y  | 消息id号                           |

#### 4.5.1.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

- 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/api.EpAddAgt`

##### 请求信息：

```json
{
  "id": 957,
  "method": "EpAddAgt",
  "params": {
    "sn": "xxxxxxxx",
    "name": "xxx"
  },
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447641115,
    "sign": "SIGN_xxxxxxxx"
  }
}
```

##### 签名原始字符串：

```
method:EpAddAgt, name:xxx, sn:xxxxxxxx, time:1447641115, userid:1111111, usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 957,
  "code": 0,
  "message": [
    {
      "agt": "A3EAAABdADQQxxxxxxxxxxx",
      "name": "我的智慧中心"
    }
  ]
}
```


---

← [上一页: 4.5 接口定义](CloudAPI-4.5-接口定义) | [下一页: 4.5.2 EpDeleteAgt 删除智慧中心](CloudAPI-4.5.2-EpDeleteAgt-删除智慧中心)

[📋 返回目录](Home)