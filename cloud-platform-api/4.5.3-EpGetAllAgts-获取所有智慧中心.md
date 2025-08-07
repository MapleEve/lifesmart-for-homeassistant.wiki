← [上一页: 4.5.2 EpDeleteAgt 删除智慧中心](CloudAPI-4.5.2-EpDeleteAgt-删除智慧中心) | [下一页: 4.5.4 EpAdd 添加设备](CloudAPI-4.5.4-EpAdd-添加设备)

---

### 4.5.3 EpGetAllAgts 获取所有智慧中心

#### 4.5.3.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                              |
|:--------------------|:-----------------|:---|:--------------------------------|
| Interface Name      | EpGetAllAgts     |    | 获取所有智慧中心                        |
| Partial URL         | api.EpGetAllAgts | Y  |                                 |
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
|                     | **method**       | Y  | EpGetAllAgts                    |
|                     | **id**           | Y  | 消息id号                           |

#### 4.5.3.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

- 请求地址：svrurl+PartialURL，例如：

`https://api.ilifesmart.com/app/api.EpGetAllAgts`

##### 请求信息：

```json
{
  "id": 957,
  "method": "EpGetAllAgts",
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
method:EpGetAllAgts, time:1447641115, userid:1111111,usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx,apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 957,
  "code": 0,
  "message": [
    {
      "agt": "A3EAAABdADQQxxxxxxxxxxx",
      "name": "我的智慧中心",
      "agt_ver": "1.0.33p1",
      "stat": 1,
      "tmzone": 8
    }
  ]
}
```


---

← [上一页: 4.5.2 EpDeleteAgt 删除智慧中心](CloudAPI-4.5.2-EpDeleteAgt-删除智慧中心) | [下一页: 4.5.4 EpAdd 添加设备](CloudAPI-4.5.4-EpAdd-添加设备)

[📋 返回目录](Home)