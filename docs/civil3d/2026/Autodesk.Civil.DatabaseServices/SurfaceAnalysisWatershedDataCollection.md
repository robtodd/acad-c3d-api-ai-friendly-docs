This class represents a collection of SurfaceAnalysisWatershedData objects for a surface watershed analysis.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSurfaceAnalysisWatershedDataCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class SurfaceAnalysisWatershedDataCollection : IEnumerable<SurfaceAnalysisWatershedData>
```

#### VB

```
Public Class SurfaceAnalysisWatershedDataCollection
	Implements IEnumerable(Of SurfaceAnalysisWatershedData)
```

#### C++

```
public ref class SurfaceAnalysisWatershedDataCollection : IEnumerable<SurfaceAnalysisWatershedData^>
```

The SurfaceAnalysisWatershedDataCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d127a31f-004e-9746-b0f3-bfc76f99e7ca.htm) | Gets the number of SurfaceAnalysisWatershedData objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b217164e-da42-ef9c-b3c1-07a85a9e30e8.htm) |  |
|  | [ParentSurfaceId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c5c86459-4970-07df-1364-8041b1400440.htm) | Gets the ObjectId of the Surface from which the watershed data is generated. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/16d1a1c8-a442-82e2-95a0-1d434d5c58f4.htm) | This method returns an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/43139eb8-c2de-41f4-54f7-c7a728ee2698.htm) | This method returns an enumerator which can be use to enumerate this collection. |

## Remarks

A watershed analysis typically contains several watershed areas. The Surface.Analysis.GetWatershedData() method
returns a collection of this type.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
