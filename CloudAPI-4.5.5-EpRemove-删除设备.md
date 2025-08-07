← [上一页: 特殊指明设备](SPOT-特殊指明设备) | [下一页: 4.5.6 EpGetAll 获取所有设备信息](CloudAPI-4.5.6-EpGetAll-获取所有设备信息)

---

### 4.5.5 EpRemove 删除设备

#### 4.5.5.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                              |
|:--------------------|:-----------------|:---|:--------------------------------|
| Interface Name      | EpRemove         |    | 删除设备                            |
| Partial URL         | api.EpRemove     | Y  |                                 |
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
|                     | **method**       | Y  | EpRemove                        |
|                     | **params**       |    |                                 |
|                     | &emsp;`agt`      | Y  | 欲删除设备的agt，为EpGetAll返回时信息        |
|                     | &emsp;`me`       | Y  | 欲删除设备me，为EpGetAll返回时信息          |
|                     | **id**           | Y  | 消息id号                           |

#### 4.5.5.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

- 请求地址：svrurl+PartialURL，例如：

`https://api.ilifesmart.com/app/api.EpRemove`

##### 请求信息：

```json
{
  "id": 46,
  "method": "EpRemove",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447642457,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {
    "agt": "A3EAAABdADQQxXxxxxxxXX",
    "me": "2832"
  }
}
```

##### 签名原始字符串：

```
method:EpRemove, agt:A3EAAABdADQQxxxxxxxxxX,me:2832, time:1447642457,userid:1111111,usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_XXXXXXXX, apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 46,
  "code": 0,
  "message": "success"
}
```


---

← [上一页: 特殊指明设备](SPOT-特殊指明设备) | [下一页: 4.5.6 EpGetAll 获取所有设备信息](CloudAPI-4.5.6-EpGetAll-获取所有设备信息)

[📋 返回目录](Home)