The survey figure style class.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesSurveyFigureStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SurveyFigureStyle : StyleBase
```

#### VB

```
Public NotInheritable Class SurveyFigureStyle
	Inherits StyleBase
```

#### C++

```
public ref class SurveyFigureStyle sealed : public StyleBase
```

The SurveyFigureStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AdditionalMarkerDivideFigureBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cac0ecd1-e573-d8c0-3345-87b7d76fcb14.htm) | Specifies the value to divide the figure by if you set the Marker Placement Method to Divide By. |
|  | [AdditionalMarkerInterval](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/76eae174-35af-2e2e-46bd-ed5017a150e2.htm) | specifies that additional markers are placed continuously along the figure. Each marker is placed outside the extents of the previous marker. |
|  | [AdditionalMarkerPlacementMethod](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5f600237-404f-1e94-47ea-5931bbad246e.htm) | Gets or sets the AdditionalMarkerPlacementMethod of survey figure style. |
|  | [AdditionalMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e9934567-eba1-6179-7c79-7fd8ed494ef3.htm) | Use these settings to specify if additional markers and marker styles to use on figures. Markers are considered additional when they are not placed at a vertex, start, mid, or endpoint on the figure. |
|  | [AlignAdditionalMarkersWithFigure](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a6fb3a9a-bf4f-8a0c-5c02-3200064c52a5.htm) | Specifies if the markers are aligned normal to the figure segments. |
|  | [AlignEndpointMarkersWithFigure](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf9d8bda-47ca-d6ab-e065-5ddab12b31d2.htm) | Specifies if the markers are aligned normal to the figure segments. |
|  | [AlignMidpointMarkersWithFigure](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/311ade67-e58e-6a81-4ecc-abc48345b608.htm) | Specifies if the markers are aligned normal to the figure segments. |
|  | [AlignVertexMarkersWithFigure](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af63ec9c-637f-3f36-afe6-84f131b72bdb.htm) | Specifies if the markers are aligned normal to the figure segments. |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [BeginningVertexMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4a85734a-f151-cfcf-9e64-4c6b49b93a8a.htm) | Gets or sets the marker style object id for BeginningVertexMarkerStyleId. |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [CrossingMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dc31f40d-acd0-adf9-9999-7866481c0588.htm) | Gets or sets the marker style object id for CrossingMarkerStyleId. |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [EndingVertexMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/209b4c9c-6783-894e-1877-f2c39a84b6ac.htm) | Gets or sets the marker style object id for EndingVertexMarkerStyleId. |
|  | [EndPointMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/07ec2632-d245-a1bd-6b03-60d4dab98ba8.htm) | Specifies the marker style for the end point of the figure. |
|  | [ExaggerateElevationBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d4625814-08d6-d4ab-cbc7-755d21498421.htm) | Gets or sets the double value by which the surface object component elevation values are scaled. |
|  | [FlattenToElevationBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f321bd87-e521-1e82-6471-326b9ed5a896.htm) | Gets or sets the double value to which the surface object component is flattened, or projected. |
|  | [InternalVertexMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/82c6e247-c3e7-ba4f-0fe5-89a2df5f2e01.htm) | Gets or sets the marker style object id for InternalVertexMarkerStyleId. |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [MidpointMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d56efea7-6b78-4355-e9fb-7c2a52539875.htm) | Use these settings to specify the marker properties for the figure Midpoint Markers component. The midpoint markers component can be used to display a marker style for the midpoint of each figure segment. |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [NetworkDisplayMode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4b133e7b-e3c5-9d96-08a8-54c444e6aa39.htm) | Specifies the display mode for figure elevations in the drawing. |
|  | [PlaceAdditionalMarkerAtFigureEndPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/20daebbc-3752-7d15-fe42-27838a96e4a7.htm) | Specify Yes to have the Marker Placement Method always places an additional marker at the end point of the figure. Note This setting overrides the setting of None in the Marker Placement Method. |
|  | [PlaceAdditionalMarkerAtFigureStartPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/659ae4ee-10ba-9c78-04e9-aea7f87d59a3.htm) | Specify Yes to have the Marker Placement Method always places an additional marker at the start point of the figure. Note This setting overrides the setting of None in the Marker Placement Method. |
|  | [StartPointMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/70dbfd40-ba80-485c-dd20-35550f973227.htm) | Specifies the marker style for the start point of the figure. |
|  | [VertexMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d9f02334-e745-78d9-317d-457ff601d9ca.htm) | Use these settings to specify the marker properties for figure Vertex Markers component. You can use the vertex markers component to create a marker style for the original data points from which the figure was created, for example the point located in field that defined the figure. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStyleModel](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f19a97a3-c691-a685-65b9-3c7f8cf0b09a.htm) | Gets the DisplayStyle object for survey figure style model view. |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4274f975-e883-3d7e-0343-6394066b335a.htm) | Gets the DisplayStyle object for survey figure style plan view. |
|  | [GetDisplayStyleProfile](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a9eef24a-e8fc-9b0f-f531-1f5ab7cef258.htm) | Gets the DisplayStyle object for survey figure style profile view. |
|  | [GetDisplayStyleSection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/304065a4-6cb7-bf13-cc2b-fd1de1949433.htm) | Gets the DisplayStyle object for survey figure style section view. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
