This class defines the QTO material list of sample line group

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesQTOMaterialList\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class QTOMaterialList : IEnumerable<QTOMaterial>,
	IDisposable
```

#### VB

```
Public NotInheritable Class QTOMaterialList
	Implements IEnumerable(Of QTOMaterial), IDisposable
```

#### C++

```
public ref class QTOMaterialList sealed : IEnumerable<QTOMaterial^>,
	IDisposable
```

The QTOMaterialList type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0c12cde7-375b-6e03-41b5-b5da05e9e11a.htm) | Gets the count of materials in the material list. |
|  | [CurveCorrectionTolerance](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7a57c113-1519-9831-5d02-07ac0fa6ebd8.htm) | Gets or sets the curve correction tolerance. |
|  | [Guid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a5b0878-8183-8448-24fd-69613883d8a0.htm) | Gets the GUID. |
|  | [IsCurveCorrectionEnabled](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9537237e-206e-8b2a-930b-110e556b30b7.htm) | Gets or sets the flag indicating whether curve correction is enabled. |
|  | [ItemGuid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/44ab2dab-f61a-97e7-e203-b7d44ee14c5d.htm) |  |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/66496e13-b5fa-7c1f-e030-aa0e2f51c199.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1082040c-d2fd-eba5-dc90-b5eddeb59d6c.htm) |  |
|  | [MaterialListGaps](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af931376-e6cf-4989-6fdc-fa6de75da872.htm) | Gets the collection of material list gap. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9638033c-55cb-64a6-e207-21c89b9da021.htm) | Gets or sets the name. |
|  | [SampleLineGroupId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f7b7c73a-0e06-fbd5-5d65-01aaa8cb8cb6.htm) | Gets the ObjectId of the sample line group. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4a0bd3d5-796a-b874-44cf-c34b71d39372.htm) | Adds an empty material with the specified name to the material list. |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8fe9856c-b460-d438-a6cf-dd6c36f74cee.htm) | Releases all resources used by the QTOMaterialList |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/64e3ef04-9b66-92c6-a331-4b8f187a477b.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bcb4a954-6eeb-6ee3-7b49-d8b3501e710f.htm) | Implement the method declare in IEnumerable interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [Remove(Guid)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2e3aba43-c79d-745a-1c88-fbb92ca26812.htm) | Removes a material specified by GUID from the material list. |
|  | [Remove(QTOMaterial)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4a9b117f-5d92-8deb-daf1-97d0f0a9e87a.htm) | Removes a material from the material list. |
|  | [Remove(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d97256bc-8ed9-8a36-d8b3-e6c4e611432a.htm) | Removes a material specified by name from the material list. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b8e84da9-1eca-cc8d-52d1-f115064bab31.htm) | Removes a material specified by index from the material list. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
