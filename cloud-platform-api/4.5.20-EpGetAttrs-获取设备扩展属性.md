← [上一页: 4.5.19 EpSetVar 控制设备(低级命令)](4.5.19-EpSetVar-控制设备(低级命令)) | [下一页: 4.5.21 EpTestRssi 测试射频设备信号强度](CloudAPI-4.5.21-EpTestRssi-测试射频设备信号强度)

---

### 4.5.20 EpGetAttrs 获取设备扩展属性

#### 4.5.20.1 JSON请求数据格式

| 类型                  | 定义                | 必须 | 描述                              |
|:--------------------|:------------------|:---|:--------------------------------|
| Interface Name      | EpGetAttrs        |    | 获取设备扩展属性                        |
| Partial URL         | api.EpGetAttrs    | Y  |                                 |
| Content Type        | application/json  | Y  |                                 |
| HTTP Method         | POST              | Y  |                                 |
| **Request Content** | **system**        |    |                                 |
|                     | &emsp;`ver`       | Y  | 1.0                             |
|                     | &emsp;`lang`      | Y  | en                              |
|                     | &emsp;`sign`      | Y  | 签名值                             |
|                     | &emsp;`userid`    | Y  | User ID                         |
|                     | &emsp;`appkey`    | Y  | appkey                          |
|                     | &emsp;`did`       | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id |
|                     | &emsp;`time`      | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒    |
|                     | **method**        | Y  | EpGetAttrs                      |
|                     | **params**        |    |                                 |
|                     | &emsp;`agt`       | Y  | 智慧中心ID                          |
|                     | &emsp;`me`        | Y  | 设备ID                            |
|                     | &emsp;`attrNames` | Y  | 属性名称数组，为JSON数组的序列化字符串           |
|                     | **id**            | Y  | 消息id号                           |

#### 4.5.20.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据；

##### 请求地址：

svrurl+PartialURL，例如：

`https://api.ilifesmart.com/app/api.EpGetAttrs`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpGetAttrs",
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
    "me": "2e97",
    "attrNames": "[\"PairCfg\"]"
  }
}
```

##### 签名原始字符串：

```
method:EpGetAttrs, agt:AGT_xxxxxxxx, attrNames:["PairCfg"],me:2e97, time:1447639497,userid:1111111,usertoken:UsERToKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx,apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": {
    "Paircfg": {
      "warning_duration": 62
    }
  }
}
```

该接口可以获取一些设备的扩展属性，当前支持的扩展属性有：

- **PairCfg**：射频设备对码配置在调用EpAdd接口添加对码设备的时候，可以设置设备扩展属性，例如动态感应器的告警持续时长。这个接口可以用于获取设备添加时设置的相应值。

提示：当前仅支持 CUBE动态感应器(SL_SC_BM)、CUBE环境感应器(SL_SC_BE)、恆星/辰星/极星 获取PairCfg值。具体请参考 添加设备(
EpAdd) 接口 optarg 参数介绍 部分。


---

← [上一页: 4.5.19 EpSetVar 控制设备(低级命令)](4.5.19-EpSetVar-控制设备(低级命令)) | [下一页: 4.5.21 EpTestRssi 测试射频设备信号强度](CloudAPI-4.5.21-EpTestRssi-测试射频设备信号强度)

[📋 返回目录](Home)