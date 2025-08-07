← [上一页: 3.2.2.范例](SPOT-3.2.2.范例) | [下一页: 接口定义: GetRemoteIdxs](SPOT-接口定义-GetRemoteIdxs)

---

## 3.3.GetRemoteIdxs 获取相应的遥控器索引列表

### 3.3.1.JSON请求数据格式

### 接口定义: GetRemoteIdxs

| 类型                  | 定义                  | 必须 | 描述                                                          |
|:--------------------|:--------------------|:---|:------------------------------------------------------------|
| Interface Name      | GetRemoteIdxs       |    | 获取相应的遥控器的索引列表                                               |
| Partial URL         | irapi.GetRemoteIdxs | Y  |                                                             |
| Content Type        | application/json    | Y  |                                                             |
| HTTP Method         | HTTP POST           | Y  |                                                             |
| **Request Content** | **system**          |    |                                                             |
|                     | &emsp;`ver`         | Y  | 1.0                                                         |
|                     | &emsp;`lang`        | Y  | en                                                          |
|                     | &emsp;`sign`        | Y  | 签名值                                                         |
|                     | &emsp;`userid`      | Y  | 该接口不涉及用户操作，这里的userid为固定值"10001"，签名时用到的usertoken也为固定值"10001" |
|                     | &emsp;`appkey`      | Y  | appkey                                                      |
|                     | &emsp;`did`         | O  | (可选)终端唯一id                                                  |
|                     | &emsp;`time`        | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                |
|                     | **method**          | Y  | GetRemoteIdxs                                               |
|                     | **params**          |    |                                                             |
|                     | &emsp;`category`    | Y  | 遥控器的category，请查看GetCategory的返回消息                            |
|                     | &emsp;`brand`       | Y  | 遥控器的brand，请查看GetBrands的返回消息                                 |
|                     | **id**              | Y  | 消息id号                                                       |

### 3.3.2.范例

• 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

• 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/irapi.GetRemoteIdxs`

• 请求信息：

```json
{
  "id": 957,
  "method": "GetRemoteIdxs",
  "params": {
    "category": "tv",
    "brand": "tcl"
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
method:GetRemoteIdxs, brand:tcl, category:tv, time:1447641115, userid:10001, usertoken:10001, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
``` 

• 回复信息：

```json
{
  "code": 0,
  "id": 957,
  "message": {
    "data": [
      "186.irxs",
      "205.irxs",
      "066.irxs",
      "..."
    ],
    "params": {
      "category": "tv",
      "brand": "tcl"
    }
  }
}
```

### 3.3.1.JSON请求数据格式


---

← [上一页: 3.2.2.范例](SPOT-3.2.2.范例) | [下一页: 接口定义: GetRemoteIdxs](SPOT-接口定义-GetRemoteIdxs)

[📋 返回目录](Home)