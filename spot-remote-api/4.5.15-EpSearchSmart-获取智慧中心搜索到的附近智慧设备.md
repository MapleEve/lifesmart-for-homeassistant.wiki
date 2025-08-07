← [上一页: 4.5.14 EpGetAgtLatestVersion 获取智慧中心最新版本](CloudAPI-4.5.14-EpGetAgtLatestVersion-获取智慧中心最新版本) | [下一页: 4.5.16 EpAddSmart 把搜索到的附近智慧设备添加到智慧中心](CloudAPI-4.5.16-EpAddSmart-把搜索到的附近智慧设备添加到智慧中心)

---

### 4.5.15 EpSearchSmart 获取智慧中心搜索到的附近智慧设备

#### 4.5.15.1 JSON请求数据格式

| 类型                  | 定义                | 必须 | 描述                                                                                                       |
|:--------------------|:------------------|:---|:---------------------------------------------------------------------------------------------------------|
| Interface Name      | EpSearchSmart     |    | 获取智慧中心搜索到的附近其它智慧设备。当需要把其它wi-Fi类智慧设备，例如摄像头、超级碗加入到智慧中心下面，需要先执行这个接口，再调用EpAddSmart接口把搜索到的wi-Fi智慧设备添加到智慧中心下面。 |
| Partial URL         | api.EpSearchSmart | Y  |                                                                                                          |
| Content Type        | application/json  | Y  |                                                                                                          |
| HTTP Method         | POST              | Y  |                                                                                                          |
| **Request Content** | **system**        |    |                                                                                                          |
|                     | &emsp;`ver`       | Y  | 1.0                                                                                                      |
|                     | &emsp;`lang`      | Y  | en                                                                                                       |
|                     | &emsp;`sign`      | Y  | 签名值                                                                                                      |
|                     | &emsp;`userid`    | Y  | User ID                                                                                                  |
|                     | &emsp;`appkey`    | Y  | appkey                                                                                                   |
|                     | &emsp;`did`       | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id                                                                          |
|                     | &emsp;`time`      | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                                                             |
|                     | **method**        | Y  | EpSearchSmart                                                                                            |
|                     | **params**        |    |                                                                                                          |
|                     | &emsp;`agt`       | Y  | 欲查询的智慧中心ID                                                                                               |
|                     | &emsp;`mode`      | Y  | 查询模式，可以填写："notexist"/"auto"。"notexist"表示仅返回搜索到的还未添加到智慧中心下面的附近智慧设备；"auto"表示返回所有搜索到的附近智慧设备                 |
|                     | **id**            | Y  | 消息id号                                                                                                    |

#### 4.5.15.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据；

- 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/api.EpSearchSmart`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpSearchSmart",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447639497,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {
    "agt": "AGT_xxxxxxxx",
    "mode": "notexist"
  }
}
```

##### 签名原始字符串：

```
method:EpSearchSmart,agt:AGT_xxxxxxxx,mode:notexist, time:1447639497, userid:1111111,usertoken:UsERToKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx,apptoken:APPTOKEN_xxxxxxxx
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": [
    {
      "lsid": "_wQBANxPIiTZEAAAAAAAAA",
      "name": "SPOT",
      "ip": "192.168.1.56",
      "ttl": 1,
      "sn": "dc:4f:22:24:d9:10"
    },
    {
      "lsid": "A9cAAEJDMzQwMDJGQTMzOA",
      "name": "camera",
      "ip": "192.168.1.224",
      "ttl": 1
    }
  ]
}
```

##### 返回参数说明：

- lsid 被搜索到的智慧设备的uuID;
- name 被搜索到的智慧设备的名称；
- ttl 搜索过程的TTL条数，可用户诊断网络；
- sn 被搜索到的智慧设备的MAC地址，并非所有的都会返回；


---

← [上一页: 4.5.14 EpGetAgtLatestVersion 获取智慧中心最新版本](CloudAPI-4.5.14-EpGetAgtLatestVersion-获取智慧中心最新版本) | [下一页: 4.5.16 EpAddSmart 把搜索到的附近智慧设备添加到智慧中心](CloudAPI-4.5.16-EpAddSmart-把搜索到的附近智慧设备添加到智慧中心)

[📋 返回目录](Home)