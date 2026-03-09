Specifies properties for the various alignment components.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesAlignmentStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class AlignmentStyle : StyleBase
```

#### VB

```
Public NotInheritable Class AlignmentStyle
	Inherits StyleBase
```

#### C++

```
public ref class AlignmentStyle sealed : public StyleBase
```

The AlignmentStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ArrowHeadOption](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2d70508c-a86f-5824-6d0a-1f63e8b3dfc6.htm) | Gets the alignment arrow head option. |
|  | [BeginPointMarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e250cef3-1d77-7e5a-ffdf-8172fa5bf770.htm) | Gets or sets the marker style object id for 'begin of alignment' points on the alignment. |
|  | [CompoundCurveIntersectPointMarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d2dc06cb-d186-2789-96df-8b3f78691c53.htm) | Gets or sets the marker style object id for 'compound curve intersection' points on the alignment. |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [CurveLineIntersectPointMarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3be8a8d1-8d38-eb5a-e133-8178a542d555.htm) | Gets or sets the marker style object id for 'curve line intersection' points on the alignment. |
|  | [CurveSpiralIntersectPointMarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e99f06b2-3eab-4083-bb07-ecc3eddd6364.htm) | Gets or sets the marker style object id for 'curve spiral intersection' points on the alignment. |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [EnableRadiusSnap](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5a35608b-918c-e34f-bafb-5e29ab55cf53.htm) | Gets or sets the boolean value that specifies whether to enable snapping when changing the curve radius value. |
|  | [EndPointMarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bb5a6af3-e530-97ed-daba-ff03cb0853f7.htm) | Gets or sets the marker style object id for 'end of alignment' points on the alignment. |
|  | [IntersectionPointMarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/375e88a6-2638-9115-18d6-c5b345a8e769.htm) | Gets or sets the marker style object id for 'point of intersection' points on the alignment. |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [LineCurveIntersectPointMarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/394df142-328c-9b63-0c0d-c30c0389a95a.htm) | Gets or sets the marker style object id for 'line curve intersection' points on the alignment. |
|  | [LineMarkerDisplayStyleSection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/20470c26-f2da-8640-86ce-7dd71fddfb5d.htm) | **Obsolete.**  Gets the display style for line markers in section view orientation. |
|  | [LineSpiralIntersectPointMarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/520d19f8-b978-e93a-12e4-1d14fc36b992.htm) | Gets or sets the marker style object id for 'line spiral intersection' points on the alignment. |
|  | [MidPointMarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/25d90a23-35f8-efbe-6dc0-23cc900f8dee.htm) | Gets or sets the marker style object id for mid points on the alignment. |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [RadiusSnapValue](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/577a8eb4-482c-2cca-91eb-8c77368ff946.htm) | Gets or sets the even increment value by which a curve radius can change using snapping. |
|  | [ReverseCurveIntersectPointMarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/80c3cc69-3075-9665-423a-27050865bc97.htm) | Gets or sets the marker style object id for 'reverse curve intersection' points on the alignment. |
|  | [ReverseSpiralIntersectPointMarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c5e44723-de81-5189-1af9-5652bf37558e.htm) | Gets or sets the marker style object id for 'reverse spiral intersection' points on the alignment. |
|  | [SpiralCurveIntersectPointMarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/119666af-54f0-a329-fdb5-d6dd88934c08.htm) | Gets or sets the marker style object id for 'spiral curve intersection' points on the alignment. |
|  | [SpiralLineIntersectPointMarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/46a36017-b927-97c4-ffbf-8ae384deb371.htm) | Gets or sets the marker style object id for 'spiral line intersection' points on the alignment. |
|  | [SpiralSpiralIntersectPointMarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/80d86090-252d-8929-a694-0996c908cc4f.htm) | Gets or sets the marker style object id for 'spiral spiral intersection' points on the alignment. |
|  | [StationReferencePointMarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3d1a9217-5038-3369-1eda-5532318425ed.htm) | Gets or sets the marker style object id for 'station reference' points on the alignment. |
|  | [ThroughPointMarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/241baef3-a332-8fcc-ee11-dd0b51f50ca4.htm) | Gets or sets the marker style object id for 'through points' on the alignment. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStyleModel](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/955f81bc-1d1e-ce97-2627-7fb1a704c256.htm) | Gets the DisplayStyle object that specifies model display properties for the Alignment component. |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/465fb5e9-285d-5076-d5fc-52f085450259.htm) | Gets the DisplayStyle object that specifies plan display properties for the Alignment component. |
|  | [GetDisplayStyleSection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3afd81d5-b8fa-2db2-80bd-66f96273cf78.htm) | Gets the DisplayStyle object that specifies the line marker in section display properties for the Alignment component. |
|  | [GetLineMarkerDisplayStyleSection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7e0fedc7-c34a-fe0f-ba48-6705eaa86653.htm) | Gets the display style for line markers in section view orientation. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
