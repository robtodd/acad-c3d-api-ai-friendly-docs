A collection of feature line point (FeatureLinePoint) objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesFeatureLinePointCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class FeatureLinePointCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<FeatureLinePoint>
```

#### VB

```
Public NotInheritable Class FeatureLinePointCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of FeatureLinePoint)
```

#### C++

```
public ref class FeatureLinePointCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<FeatureLinePoint^>
```

The FeatureLinePointCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3715c49b-798c-65d3-f787-45539468aa69.htm) | Gets the ObjectId of the parent Corridor. |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4f74bf2a-b802-7e07-42bc-0881a5a57dc7.htm) | Gets the number of FeatureLinePoint objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/55267928-0037-636a-69af-b2ce694199ca.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/373988c1-a25f-bdfe-db4c-891939d450c6.htm) | Implements the method declared in the IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8999622f-f9ea-3f09-0b37-70317e53b3a8.htm) | Implements the method declared in the IEnumerable interface. This method return an enumerator which can be used to enumerate this collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
