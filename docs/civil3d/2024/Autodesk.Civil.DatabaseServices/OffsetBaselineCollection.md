Exposed by the [Corridor](Corridor.md) object, it contains the
collection of [OffsetBaseline](OffsetBaseline.md) objects for the corridor.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesOffsetBaselineCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class OffsetBaselineCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<OffsetBaseline>
```

#### VB

```
Public NotInheritable Class OffsetBaselineCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of OffsetBaseline)
```

#### C++

```
public ref class OffsetBaselineCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<OffsetBaseline^>
```

The OffsetBaselineCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d61b315a-dc5b-99a1-dcc9-5524d546a5fb.htm) | Gets the ObjectId of the parent [Corridor](Corridor.md). |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8c9aff5c-6d7a-f94d-f6c8-629a20ef94dd.htm) | Gets the number of BaseBaseline objects in the collection. |
|  | [ItemGuid](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/87936872-d8d3-d401-7beb-f645f6b9d38b.htm) |  |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/673b2a02-25ae-7c74-4c38-433b7716b626.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/facee3c3-1274-87d2-5b7c-c2f1f6381724.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0b6b1581-1b51-a681-91a8-e15492eb60b5.htm) | Implements the method declared in the IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1a2597be-1725-a7f5-ab48-3513cbdc6b25.htm) | Implements the method declared in the IEnumerable interface. This method return an enumerator which can be used to enumerate this collection. |
|  | [OffsetBaselineNames](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a33f3d3b-817f-e55e-9375-a296ed1b9408.htm) | Gets an array of OffsetBaseline names. |

## Remarks

There are two kinds of offset baselines, OffsetBaseline and HardcodedOffsetBaseline, and this collection
provides access to both.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)

[OffsetBaseline class.](OffsetBaseline.md)
