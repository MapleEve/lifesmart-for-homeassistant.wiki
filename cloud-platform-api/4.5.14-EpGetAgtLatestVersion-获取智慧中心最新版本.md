← [上一页: 4.5.13 EpRebootAgt 重启智慧中心](CloudAPI-4.5.13-EpRebootAgt-重启智慧中心) | [下一页: 4.5.15 EpSearchSmart 获取智慧中心搜索到的附近智慧设备](SPOT-4.5.15-EpSearchSmart-获取智慧中心搜索到的附近智慧设备)

---

### 4.5.14 EpGetAgtLatestVersion 获取智慧中心最新版本

#### 4.5.14.1 JSON请求数据格式

| 类型                  | 定义                        | 必须 | 描述                              |
|:--------------------|:--------------------------|:---|:--------------------------------|
| Interface Name      | EpGetAgtLatestVersion     |    | 获取智慧中心最新版本                      |
| Partial URL         | api.EpGetAgtLatestVersion | Y  |                                 |
| Content Type        | application/json          | Y  |                                 |
| HTTP Method         | POST                      | Y  |                                 |
| **Request Content** | **system**                |    |                                 |
|                     | &emsp;`ver`               | Y  | 1.0                             |
|                     | &emsp;`lang`              | Y  | en                              |
|                     | &emsp;`sign`              | Y  | 签名值                             |
|                     | &emsp;`userid`            | Y  | User ID                         |
|                     | &emsp;`appkey`            | Y  | appkey                          |
|                     | &emsp;`did`               | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id |
|                     | &emsp;`time`              | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒    |
|                     | **method**                | Y  | EpGetAgtLatestVersion           |
|                     | **params**                |    |                                 |
|                     | &emsp;`agt`               | Y  | 欲查询的智慧中心ID                      |
|                     | **id**                    | Y  | 消息id号                           |

#### 4.5.14.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据；

- 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/api.EpGetAgtLatestVersion`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpGetAgtLatestVersion",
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
method:EpGetAgtLatestVersion, agt:AGT_xxxxxxxx, time:1447639497,userid:1111111,usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": {
    "newestVersion": "NEWEST_VERSION",
    "stableVersion": "STABLE_VERSION"
  }
}
```

##### 返回参数说明：

- **newestVersion**：当前最新版本。当前发布的最新版本，不强制用户升级，用户自由选择，可以选择升级，也可以选择忽略，一般体验最新的功能或小的Bug修复会更新最新版本。
- **stableVersion**：当前稳定版本。若当前智慧中心版本号低于稳定版本，则必须提醒用户升级智慧中心版本号，一般有大的功能更新或大的Bug修复将会更新稳定版本。

智慧中心的当前版本号请参考EpGetAllAgts APl调用返回的智慧中心 agt_ver属性。


---

← [上一页: 4.5.13 EpRebootAgt 重启智慧中心](CloudAPI-4.5.13-EpRebootAgt-重启智慧中心) | [下一页: 4.5.15 EpSearchSmart 获取智慧中心搜索到的附近智慧设备](SPOT-4.5.15-EpSearchSmart-获取智慧中心搜索到的附近智慧设备)

[📋 返回目录](Home)