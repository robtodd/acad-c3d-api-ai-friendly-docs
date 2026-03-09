This class represents the band collection in a SectionView.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesGraphBandSet](GraphBandSet.md)\
    Autodesk.Civil.DatabaseServicesSectionViewBandSet\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SectionViewBandSet : GraphBandSet
```

#### VB

```
Public NotInheritable Class SectionViewBandSet
	Inherits GraphBandSet
```

#### C++

```
public ref class SectionViewBandSet sealed : public GraphBandSet
```

The SectionViewBandSet type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [MatchIncrementToGridIntervals](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae238583-1bb1-c2e3-18c8-0e9ead5d3797.htm) | Specifies if the data band major/minor interval distances for graph matches the graph style’s major/minor grid spacing intervals.  (Inherited from [GraphBandSet](GraphBandSet.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetBottomBandItems](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8b488727-ab24-e6e9-bf9b-3c52192c359d.htm) | Gets the bottom band items collection from the SectionView. |
|  | [GetTopBandItems](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3d389f3f-67cd-83a9-2ae9-6d48a8be5708.htm) | Gets the top band items collection from the SectionView. |
|  | [ImportBandSetStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/566b1bbe-3c0e-d3c4-f2e5-d58f7bf3b91e.htm) | Import an existing band set style to the current graph.  (Overrides [GraphBandSetImportBandSetStyle(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5ba9ef1f-80e1-24d9-7464-29fa64ba9313.htm)) |
|  | [SaveAsBandSetStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d18e4c32-06f3-b971-7a88-b432a7cdd425.htm) | Saves the current band set data as a band set style.  (Inherited from [GraphBandSet](GraphBandSet.md)) |
|  | [SetBottomBandItems](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9a985981-2702-7f91-c5d1-d46cc6c1ee4c.htm) | Sets the bottom band items to the SectionView. |
|  | [SetTopBandItems](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4d173ade-0684-4937-3aea-c89d72a0c7de.htm) | Sets the top band items to the SectionView. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
