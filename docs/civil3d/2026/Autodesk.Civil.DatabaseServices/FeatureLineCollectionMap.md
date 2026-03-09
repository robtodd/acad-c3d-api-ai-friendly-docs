A collection of multiple feature line collections (FeatureLineCollection) objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesFeatureLineCollectionMap\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class FeatureLineCollectionMap : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<FeatureLineCollection>
```

#### VB

```
Public NotInheritable Class FeatureLineCollectionMap
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of FeatureLineCollection)
```

#### C++

```
public ref class FeatureLineCollectionMap sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<FeatureLineCollection^>
```

The FeatureLineCollectionMap type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9df1ed52-4611-e7e4-81cd-370d06d0e389.htm) | Gets the ObjectId of the parent Corridor. |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ebc2debb-542d-0064-5a87-3baed6613da1.htm) | Gets the number of FeatureLineCollection objects in the collection. |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7e128670-ef1e-f2a7-8ad7-5885ef21053e.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/91c6d4a0-0c4c-fcc1-acd8-7b7bd38cd00c.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CodeNames](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cec7982a-0c16-5437-284f-d62c99c18c7e.htm) | Gets an array of code names used in all feature lines in the collection. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/407217e8-ea29-b44b-1c4c-dc3439fd7563.htm) | Implements the method declared in the IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a1164900-6812-7031-1cf2-37ec8bec1010.htm) | Implements the method declared in the IEnumerable interface. This method return an enumerator which can be used to enumerate this collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
