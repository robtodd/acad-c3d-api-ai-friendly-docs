A collection of [Baseline](Baseline.md) objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesBaselineCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class BaselineCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<Baseline>
```

#### VB

```
Public NotInheritable Class BaselineCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of Baseline)
```

#### C++

```
public ref class BaselineCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<Baseline^>
```

The BaselineCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6eedc86b-06fe-baf4-e0f4-166ca098f516.htm) | Gets the ObjectId of the parent [Corridor](Corridor.md). |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f502e9dc-3e51-b2dc-cb35-993af6352f5a.htm) | Gets the number of [Baseline](Baseline.md) objects in the collection. |
|  | [ItemGuid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/21cd10ba-7571-8f22-40e6-62e5fb32429b.htm) |  |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ea69ba6e-0fc6-3ef7-7a8a-f956f390665d.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d8169924-89f1-ce7b-9a47-eb694021bb6e.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(String, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b08e0fd0-94c7-31f7-1268-928e294ece56.htm) | Adds a baseline with the given baseline name, feature line. |
|  | [Add(String, ObjectId, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0d8dcc9c-ce8c-af03-0c0a-f2911e4647a8.htm) | Adds a baseline with the given baseline name, alignment and profile. |
|  | [Add(String, String, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3cb15825-b995-2735-225b-a725d36f8d05.htm) | Adds a baseline with the given baseline name, alignment and profile. |
|  | [AddGUIDBaseline](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7e8e8768-4dac-5b1e-7930-dbc2a487d9c1.htm) | Adds a baseline with the given baseline name, alignment, profile, and GUID. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ddffcc6f-ff9e-492b-2719-47da3f931a58.htm) | Implement the method declare in IEnumerable interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fa627f5c-66c5-7d4e-012f-e32d9867253e.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [Remove(Baseline)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c7e78e05-4673-c1dd-454b-00431ed259c7.htm) | Removes the given [Baseline](Baseline.md) object. |
|  | [Remove(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/376fab17-0d50-5403-15b1-3291e8442f5c.htm) | Removes the [Baseline](Baseline.md) with the given name. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/28d2bd4d-70a2-ee74-d4fe-6e16d0e73dd3.htm) | Removes the [Baseline](Baseline.md) at the specified index. |

## Remarks

The [Corridor](Corridor.md) object exposes a property 'Baselines', which
returns this collection to allow access to all the contained [Baseline](Baseline.md) objects.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)

[Baseline class](Baseline.md)

[Corridor class](Corridor.md)
