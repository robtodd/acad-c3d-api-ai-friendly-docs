A collection of feature line component (FeatureLineComponent) objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesFeatureLineComponentCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class FeatureLineComponentCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<FeatureLineComponent>
```

#### VB

```
Public NotInheritable Class FeatureLineComponentCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of FeatureLineComponent)
```

#### C++

```
public ref class FeatureLineComponentCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<FeatureLineComponent^>
```

The FeatureLineComponentCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7b1c04ff-c990-99d7-dbac-237b33e6e0a8.htm) | Gets the ObjectId of the parent Corridor. |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c6882388-225b-dce4-a483-5fa616ff4959.htm) | Gets the number of FeatureLineComponent objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1e952b8b-4b43-6f43-dbb4-a64b5e073884.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fce91944-f8b8-9cb1-2dfa-8cae428874bb.htm) | Adds a new FeatureLineComponent from a CorridorFeatureLine. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/652389a3-a8cf-d102-cf05-ef742be2bc8b.htm) | Implements the method declared in the IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/39ad05b2-2955-9ad6-6cc1-2309e6fea4b3.htm) | Implements the method declared in the IEnumerable interface. This method return an enumerator which can be used to enumerate this collection. |
|  | [Remove](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3c3076e3-bcf0-af92-b0dc-49be2eb46850.htm) | Removes the specified FeatureLineComponent object. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d0173f36-da7c-5175-1fa9-b9d04f2d0b79.htm) | Removes an item at the given index. |
|  | [Swap](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f46caf27-25ca-11d9-f3df-77571c9886c4.htm) | Change the boundary draw order by Swapping the position of two FeatureLineComponent. |
|  | [SwapAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1373cd9a-4cfb-89ba-539d-2b0abe55208b.htm) | Change the boundary draw order by Swapping the position of FeatureLineComponent by index. |
|  | [Validate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/16009950-1648-3e6f-5bfe-5b4666621942.htm) | Verifies whether the feature line components construct a well formed polygon (without crossing on itself). |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
