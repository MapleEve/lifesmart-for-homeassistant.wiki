← [上一页: 4.5.9 EpsSet 控制多个设备](CloudAPI-4.5.9-EpsSet-控制多个设备) | [下一页: 4.5.11 SceneSet 触发场景](CloudAPI-4.5.11-SceneSet-触发场景)

---

### 4.5.10 SceneGet 获取场景

#### 4.5.10.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                              |
|:--------------------|:-----------------|:---|:--------------------------------|
| Interface Name      | SceneGet         |    | 获取场景                            |
| Partial URL         | api.SceneGet     | Y  |                                 |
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
|                     | **method**       | Y  | SceneGet                        |
|                     | **params**       |    |                                 |
|                     | &emsp;`agt`      | Y  | 欲查询设备的agt                       |
|                     | **id**           | Y  | 消息id号                           |

#### 4.5.10.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX, 实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX, 实际需要填写真实数据；

- 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/api.SceneGet`

##### 请求信息：

```json
{
  "id": 974,
  "method": "SceneGet",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447639497,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {
    "agt": "AGT_xxxxxxxx"
  }
}
```

##### 签名原始字符串：

```
method:SceneGet, agt:AGT_xxxxxxxx, time:1447639497,userid:1111111, usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": [
    {
      "id": "aaaaaaaa",
      "name": "testscene",
      "desc": "testscenessss",
      "cls": "scene"
    },
    {
      "id": "bbbbbbb",
      "name": "testscenel",
      "desc": "testscene2",
      "cls": "scene"
    }
  ]
}
```


---

← [上一页: 4.5.9 EpsSet 控制多个设备](CloudAPI-4.5.9-EpsSet-控制多个设备) | [下一页: 4.5.11 SceneSet 触发场景](CloudAPI-4.5.11-SceneSet-触发场景)

[📋 返回目录](Home)