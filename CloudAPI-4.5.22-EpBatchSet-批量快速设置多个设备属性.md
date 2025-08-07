← [上一页: 4.5.21 EpTestRssi 测试射频设备信号强度](CloudAPI-4.5.21-EpTestRssi-测试射频设备信号强度) | [下一页: 4.5.23 EpSearchIDev 获取智慧中心搜索到的附近IP网络设备](CloudAPI-4.5.23-EpSearchIDev-获取智慧中心搜索到的附近IP网络设备)

---

### 4.5.22 EpBatchSet 批量快速设置多个设备属性

#### 4.5.22.1 JSON请求数据格式

该接口是一个批量操作接口，用于快速设置多个设备的属性。例如一次开启或关闭多个开关/插座/灯光等场景模式的操作。

该接口会在内部进行优化处理，减少设备处理命令的时间，保证让用户拥有良好的体验。并且该接口支持三种不同速度等级的操作，分别应用于不同的场景需求。

| 类型                  | 定义                | 必须 | 描述                                                                               |
|:--------------------|:------------------|:---|:---------------------------------------------------------------------------------|
| Interface Name      | EpBatchSet        |    | 批量快速设置同一个智慧中心下的设备属性                                                              |
| Partial URL         | api.EpBatchSet    | Y  |                                                                                  |
| Content Type        | application/json  | Y  |                                                                                  |
| HTTP Method         | POST              | Y  |                                                                                  |
| **Request Content** | **system**        |    |                                                                                  |
|                     | &emsp;`ver`       | Y  | 1.0                                                                              |
|                     | &emsp;`lang`      | Y  | en                                                                               |
|                     | &emsp;`sign`      | Y  | 签名值                                                                              |
|                     | &emsp;`userid`    | Y  | User ID                                                                          |
|                     | &emsp;`appkey`    | Y  | appkey                                                                           |
|                     | &emsp;`did`       | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id                                                  |
|                     | &emsp;`time`      | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                                     |
|                     | **method**        | Y  | EpBatchSet                                                                       |
|                     | **params**        |    |                                                                                  |
|                     | &emsp;`agt`       | Y  | 智慧中心ID                                                                           |
|                     | &emsp;`ioItems`   | Y  | IO属性集合，为JSON数组的序列化字符串。每条IO属性如下：{ "me":"2711", "idx":"L1", "type":0x81, "val":1 } |
|                     | &emsp;`speed`     | N  | 速度等级，当前支持三种：0-正常(normal)，1-快速(fast)，2-极速(extreme)，缺省为0                           |
|                     | &emsp;`retry`     | N  | 重试次数，缺省为2。在速度为normal、fast方式下才有效。取值范围为[0,5]                                       |
|                     | &emsp;`checkIost` | N  | 是否检查IO状态，等于1表示检查IO状态。在速度为normal、fast方式下才有效                                       |
|                     | &emsp;`uid`       | N  | 该次命令的唯一识别码。防止频繁下发重复指令                                                            |
|                     | **id**            | Y  | 消息id号                                                                            |

#### 4.5.22.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据;  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据；

##### 请求地址：

svrurl+PartialURL，例如：

`https://api.ilifesmart.com/app/api.EpBatchset`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpBatchSet",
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
    "ioItems": "[{\"me\":\"2f14\",\"idx\":\"L2\",\"type\":129,\"val\":1},{\"me\":\"2f14\",\"idx\":\"L1\",\"type\":129,\"val\":1},{\"me\":\"2f14\",\"idx\":\"L3\",\"type\":129,\"val\":1},{\"me\":\"2f13\",\"idx\":\"L1\",\"type\":129,\"val\":1},{\"me\":\"2f0f\",\"idx\":\"L2\",\"type\":129,\"val\":1},{\"me\":\"2f0f\",\"idx\":\"L1\",\"type\":129,\"val\":1},{\"me\":\"2f0f\",\"idx\":\"L3\",\"type\":129,\"val\":1},{\"me\":\"2f50\",\"idx\":\"L2\",\"type\":129,\"val\":1},{\"me\":\"2f50\",\"idx\":\"L1\",\"type\":129,\"val\":1},{\"me\":\"2f10\",\"idx\":\"L2\",\"type\":129,\"val\":1},{\"me\":\"2f10\",\"idx\":\"L1\",\"type\":129,\"val\":1},{\"me\":\"2f72\",\"idx\":\"L1\",\"type\":129,\"val\":1},{\"me\":\"2f71\",\"idx\":\"L2\",\"type\":129,\"val\":1},{\"me\":\"2f71\",\"idx\":\"L1\",\"type\":129,\"val\":1},{\"me\":\"8141\",\"idx\":\"L\",\"type\":129,\"val\":1}]",
    "speed": 1,
    "uid": "TEST"
  }
}
```

##### 签名原始字符串：

```
method:EpBatchSet, agt:AGT_xxxxxxxx,ioItems:[{"me": "2f14", "idx": "L2", "type":129, "val":1}, {"me":"2f14", "idx": "L1", "type": 129, "val":1}, {"me":"2f14", "idx":"L3", "type":129, "val":1}, {"me":"2f13","idx":"L1", "type":129, "val":1}, {"me":"2f0f", "idx":"L2", "type": 129, "val": 1}, {"me":"2f0f", "idx":"L1", "type": 129, "val": 1}, {"me":"2f0f", "idx":"L3", "type": 129, "val": 1}, {"me": "2f50", "idx": "L2", "type": 129, "val": 1}, {"me":"2f50","idx":"L1","type":129,"val":1},{"me":"2f10", "idx": "L2", "type": 129, "val":1}, {"me": "2f10", "idx": "L1", "type":129,"val":1},{"me":"2f72","idx":"L1","type":129, "val": 1}, {"me": "2f71", "idx": "L2", "type": 129, "val": 1}, {"me":"2f71", "idx":"L1", "type":129,"val":1}, {"me":"8141", "idx":"L", "type":129, "val": 1}], speed:1,uid:TEST, time:1550748304, userid:1111111, usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": {
    "failedIoitems": [
      {
        "me": "2f0f",
        "idx": "L1",
        "val": 1,
        "type": 129,
        "ret": 10013,
        "retMsg": "ENR"
      },
      {
        "me": "2f0f",
        "idx": "L3",
        "type": 129,
        "val": 1,
        "ret": 10013,
        "retMsg": "ENR"
      }
    ]
  }
}
```

##### 返回属性说明：

message.failedIoItems属性指明了执行失败的Items列表，若所有的item都执行成功，则该属性为空。若当前speed处于极速(extreme)
模式，则将不会返回failedIoItems属性。

#### 4.5.22.3 speed参数说明

| 参数值 | 参数描述                                                                                                                                                                                                                         |
|:----|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0   | **正常(normal)** 为缺省方式。<br/>按照正常方式执行命令，所有命令操作串行执行，并且需要等待上一条命令的反馈结果之后再继续执行下一条命令。<br/>由于需要等待每一条命令的反馈结果，因此子设备得到执行的时间也会变长，并且用户感官体验上设备执行时间也长。<br/>**特点：【用户体验慢，接口执行时间长，保证准确性】**                                                      |
| 1   | **快速(fast)**<br/>先对子设备执行一遍不需要等待反馈结果快速下发，然后再执行一遍需要等待反馈结果的正常下发。<br/>第一遍保证大部分子设备快速得到执行机会，用户感官体验上会很快，<br/>第二遍保证第一次快速执行过程中失败的命令再次得到执行，确保执行结果的准确性。<br/>由于执行了两次下发，整体命令执行总耗时最长，但第一遍快速下发很好的保证了用户体验。<br/>**特点：【用户体验快，接口执行时间最长，保证准确性】** |
| 2   | **极速(extreme)**<br/>直接对子设备执行一遍不需要等待反馈结果的快速下发。<br/>由于仅仅对子设备执行一遍快速下发，因此执行时间将最短。<br/>但在子设备列表比较多的情况下，存在部分子设备执行失败的可能性。但该方式仍然会保证大部分子设备执行是成功的，并且接口调用耗时最短。<br/>**特点：【用户体验快，接口执行时间短，不保证准确性】**                                         |


---

← [上一页: 4.5.21 EpTestRssi 测试射频设备信号强度](CloudAPI-4.5.21-EpTestRssi-测试射频设备信号强度) | [下一页: 4.5.23 EpSearchIDev 获取智慧中心搜索到的附近IP网络设备](CloudAPI-4.5.23-EpSearchIDev-获取智慧中心搜索到的附近IP网络设备)

[📋 返回目录](Home)