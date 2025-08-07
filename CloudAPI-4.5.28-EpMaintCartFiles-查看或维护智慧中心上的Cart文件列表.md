← [上一页: 4.5.27 EpMaintAgtRM 备份或恢复智慧中心上的配置](ZigBee-4.5.27-EpMaintAgtRM-备份或恢复智慧中心上的配置) | [下一页: 4.5.29 EpConfigAgt 设置智慧中心配置](CloudAPI-4.5.29-EpConfigAgt-设置智慧中心配置)

---

### 4.5.28 EpMaintCartFiles 查看或维护智慧中心上的Cart文件列表

#### 4.5.28.1 JSON请求数据格式

| 类型                  | 定义                   | 必须 | 描述                                                                                                                                           |
|:--------------------|:---------------------|:---|:---------------------------------------------------------------------------------------------------------------------------------------------|
| Interface Name      | EpMaintCartFiles     |    | 查看或维护智慧中心上的cart文件列表                                                                                                                          |
| Partial URL         | api.EpMaintCartFiles | Y  |                                                                                                                                              |
| Content Type        | application/json     | Y  |                                                                                                                                              |
| HTTP Method         | POST                 | Y  |                                                                                                                                              |
| **Request Content** | **system**           |    |                                                                                                                                              |
|                     | &emsp;`ver`          | Y  | 1.0                                                                                                                                          |
|                     | &emsp;`lang`         | Y  | en                                                                                                                                           |
|                     | &emsp;`sign`         | Y  | 签名值                                                                                                                                          |
|                     | &emsp;`userid`       | Y  | User ID                                                                                                                                      |
|                     | &emsp;`appkey`       | Y  | appkey                                                                                                                                       |
|                     | &emsp;`did`          | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id                                                                                                              |
|                     | &emsp;`time`         | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                                                                                                 |
|                     | **method**           | Y  | EpMaintCartFiles                                                                                                                             |
|                     | **params**           |    |                                                                                                                                              |
|                     | &emsp;`agt`          | Y  | 智慧中心ID                                                                                                                                       |
|                     | &emsp;`act`          | Y  | 操作指令，类型为字符串，当前可以为如下：<br/>- AddByUrl：告知URL地址，下载Cart文件到智慧中心；<br/>- AddByBin：直接提供Cart文件的原始数据给智慧中心；<br/>- Query：查询cart文件信息<br/>- Remove：删除Cart文件 |

| | &emsp;`actargs`    | O | 操作指令参数，数据为JSON对象的序列化字符串。操作指令参数与操作指令一一对应，定义如下：<br/>-
AddByUrl：{key，url}，url参数指明可被下载的Cart文件的地址，url必须为HTTP或HTTPS协议；key为可选参数，若不提供key则key为url提供的下载地址中的文件名称，请谨慎使用key参数，key参数的命名必须正确，否则操作将可能失败，若无必要，无需设置key参数，使用缺省名称即可。<br/>-
AddByBin: {key,
cont}，key指明该Cart文件的标识，不同于AddByUrl，这里key必须提供，不能为空，cont指明Cart文件内容，为便在JSON中传输，cont为原始Cart文件的标准Base64编码；<br/>-
Query：actargs可以不用提供;<br/>-
Remove：{keys}，keys指明需要移除的Cart文件，若keys=true则表明删除该智慧中心下所有的Cart文件，若keys=["key1", "key2"]
则表示批量删除数组指明的Cart文件集，若keys="key1"则表示删除特定的Cart文件; |
| | **id**             | Y | 消息id号 |

#### 4.5.28.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据；

##### 请求地址：

svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/api.EpMaintCartFiles`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpMaintCartFiles",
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
    "act": "AddByUrl",
    "actargs": "{\"uri\":\"`https://x.cololight.com/mweb/attach/upload/coloxxtemp/kt6_9AB807.rom`\"}"
  }
}
```

##### 签名原始字符串：

```
method:EpMaintCartFiles,act:AddByUrl, actargs:{"url": "`https://x.cololight.com/mweb/attach/upload/coloxxtemp/kt6_9AB807.rom`"},agt:AGT_xxxxxxxx,time:1447639497,userid:1111111,usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": "success"
}
```

**提示：**

若是查询命令，则返回的Cart文件列表如下所示：

```json
{
  "code": 0,
  "message": {
    "MAXFILELEN": 1048576,
    "MAXSTORESIZE": 5242880,
    "files": [
      {
        "key": "kt6_9AB807.rom",
        "size": 55462
      }
    ]
  }
}
```

说明：

- MAXFILELEN：指明单个Cart文件允许的最大大小，单位byte
- MAXSTORESIZE：指明整个磁盘空间的最大容量，单位byte
- key：标识该Cart文件
- size：指明该Cart文件的大小


---

← [上一页: 4.5.27 EpMaintAgtRM 备份或恢复智慧中心上的配置](ZigBee-4.5.27-EpMaintAgtRM-备份或恢复智慧中心上的配置) | [下一页: 4.5.29 EpConfigAgt 设置智慧中心配置](CloudAPI-4.5.29-EpConfigAgt-设置智慧中心配置)

[📋 返回目录](Home)